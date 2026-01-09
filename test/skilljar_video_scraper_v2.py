#!/usr/bin/env python3
"""
Enhanced Skilljar Video Course Scraper with Selenium support
"""

import requests
import re
import json
import time
import random
import os
import sys
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import subprocess
from pathlib import Path
import logging
from typing import List, Dict, Optional, Tuple
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('video_scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class EnhancedSkilljarVideoScraper:
    def __init__(self, proxy_url: str = None, use_selenium: bool = True):
        self.base_url = "https://anthropic.skilljar.com"
        self.target_url = "https://anthropic.skilljar.com/claude-code-in-action/303233"
        self.output_dir = Path("/mnt/disk01/workspaces/worksummary/agents/08-视频课程")
        self.proxy_url = proxy_url
        self.use_selenium = use_selenium
        self.session = requests.Session()

        # Anti-detection headers and configuration
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ]

        # Setup session
        self._setup_session()

    def _setup_session(self):
        """Configure session with proxy"""
        if self.proxy_url:
            self.session.proxies = {
                'http': self.proxy_url,
                'https': self.proxy_url
            }
            logger.info(f"Using proxy: {self.proxy_url}")

        self.session.headers.update({
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': random.choice(self.user_agents)
        })

    def _setup_selenium_driver(self) -> Optional[webdriver.Chrome]:
        """Setup Selenium Chrome driver with proxy"""
        try:
            chrome_options = Options()
            chrome_options.add_argument('--headless')  # Run in headless mode
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-gpu')
            chrome_options.add_argument('--window-size=1920,1080')

            # Add proxy if provided
            if self.proxy_url:
                proxy_parts = self.proxy_url.replace('http://', '').split(':')
                proxy_host = proxy_parts[0]
                proxy_port = proxy_parts[1] if len(proxy_parts) > 1 else '7890'
                chrome_options.add_argument(f'--proxy-server=http://{proxy_host}:{proxy_port}')
                logger.info(f"Using proxy in Selenium: {proxy_host}:{proxy_port}")

            # User agent
            chrome_options.add_argument(f'--user-agent={random.choice(self.user_agents)}')

            # Create driver
            driver = webdriver.Chrome(options=chrome_options)
            logger.info("Selenium Chrome driver initialized successfully")
            return driver

        except WebDriverException as e:
            logger.error(f"Failed to initialize Chrome driver: {e}")
            logger.info("Please ensure Chrome and chromedriver are installed")
            return None
        except Exception as e:
            logger.error(f"Unexpected error setting up Selenium: {e}")
            return None

    def _extract_api_endpoints(self, soup: BeautifulSoup) -> List[str]:
        """Extract potential API endpoints from the page"""
        endpoints = []

        # Look for API endpoints in script tags
        script_tags = soup.find_all('script')
        for script in script_tags:
            if script.string:
                # Look for common API patterns
                api_patterns = [
                    r'"api_url":\s*"([^"]+)"',
                    r'"/api/([^"]+)"',
                    r'"endpoint":\s*"([^"]+)"',
                    r'https://[^"]*\.json'
                ]

                for pattern in api_patterns:
                    matches = re.findall(pattern, script.string)
                    for match in matches:
                        if 'api' in match or 'json' in match:
                            full_url = urljoin(self.base_url, match) if not match.startswith('http') else match
                            endpoints.append(full_url)

        return list(set(endpoints))  # Remove duplicates

    def _fetch_lesson_data_via_api(self) -> List[Dict]:
        """Try to fetch lesson data via API endpoints"""
        lessons = []

        # Common Skilljar API endpoints
        api_endpoints = [
            '/api/v1/courses/claude-code-in-action/303233/lessons',
            '/api/v2/courses/claude-code-in-action/303233/lessons',
            '/student/courses/claude-code-in-action/303233/lessons.json',
        ]

        for endpoint in api_endpoints:
            try:
                url = urljoin(self.base_url, endpoint)
                logger.info(f"Trying API endpoint: {url}")

                response = self.session.get(url, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    lessons.extend(self._parse_lessons_from_api(data))
                    logger.info(f"Found {len(lessons)} lessons via API")

            except Exception as e:
                logger.debug(f"API endpoint {endpoint} failed: {e}")
                continue

        return lessons

    def _parse_lessons_from_api(self, data: Dict) -> List[Dict]:
        """Parse lessons from API response"""
        lessons = []

        def extract_lessons(obj, path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if any(keyword in key.lower() for keyword in ['lesson', 'chapter', 'video', 'content']):
                        if isinstance(value, dict):
                            if 'id' in value or 'title' in value or 'url' in value:
                                lessons.append(value)
                        elif isinstance(value, list):
                            for item in value:
                                if isinstance(item, dict):
                                    lessons.append(item)
                    extract_lessons(value, path + '.' + key if path else key)
            elif isinstance(obj, list):
                for item in obj:
                    extract_lessons(item, path)

        extract_lessons(data)
        return lessons

    def _scrape_with_selenium(self) -> List[Dict]:
        """Use Selenium to scrape dynamically loaded content"""
        if not self.use_selenium:
            return []

        logger.info("Using Selenium to scrape dynamic content")

        driver = self._setup_selenium_driver()
        if not driver:
            return []

        try:
            # Navigate to the page
            driver.get(self.target_url)

            # Wait for content to load
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Wait a bit more for dynamic content
            time.sleep(5)

            # Scroll down to trigger lazy loading
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)

            # Get page source
            page_source = driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')

            # Extract video and lesson information
            content = self._extract_all_content(soup)

            # Also check for lesson links
            lesson_links = self._find_lesson_links(soup)
            content.extend(lesson_links)

            return content

        except TimeoutException:
            logger.error("Timeout while loading page with Selenium")
            return []
        except Exception as e:
            logger.error(f"Error with Selenium scraping: {e}")
            return []
        finally:
            driver.quit()

    def _extract_all_content(self, soup: BeautifulSoup) -> List[Dict]:
        """Extract all video and lesson content"""
        content = []

        # Extract from scripts
        script_tags = soup.find_all('script')
        for script in script_tags:
            if script.string:
                # Look for various data patterns
                patterns = [
                    (r'window\.__INITIAL_STATE__\s*=\s*({.+?});', 'initial_state'),
                    (r'window\.__COURSE_DATA__\s*=\s*({.+?});', 'course_data'),
                    (r'window\.__LESSON_DATA__\s*=\s*({.+?});', 'lesson_data'),
                    (r'"lessons"\s*:\s*(\[.+?\])', 'lessons_array'),
                    (r'"course_content"\s*:\s*(\[.+?\])', 'content_array')
                ]

                for pattern, name in patterns:
                    matches = re.findall(pattern, script.string, re.DOTALL)
                    for match in matches:
                        try:
                            data = json.loads(match)
                            extracted = self._extract_videos_from_data(data)
                            content.extend(extracted)
                        except json.JSONDecodeError:
                            continue

        # Look for direct video elements
        video_elements = soup.find_all(['video', 'iframe'])
        for element in video_elements:
            if element.name == 'video':
                src = element.get('src') or element.find('source', {'src': True})
                if src:
                    content.append({
                        'url': src.get('src') if hasattr(src, 'get') else src,
                        'type': 'video',
                        'title': element.get('title', 'Unknown Video'),
                        'format': 'mp4'
                    })
            elif element.name == 'iframe':
                src = element.get('src', '')
                if any(domain in src for domain in ['youtube.com', 'vimeo.com', 'wistia.com']):
                    content.append({
                        'url': src,
                        'type': 'iframe',
                        'platform': self._detect_video_platform(src),
                        'title': element.get('title', 'Embedded Video')
                    })

        return content

    def _find_lesson_links(self, soup: BeautifulSoup) -> List[Dict]:
        """Find lesson/course links on the page"""
        links = []

        # Look for lesson navigation
        lesson_selectors = [
            'a[href*="/lesson"]',
            'a[href*="/chapter"]',
            'a[href*="/watch"]',
            '.lesson-link',
            '.chapter-link',
            '.course-item a'
        ]

        for selector in lesson_selectors:
            elements = soup.select(selector)
            for element in elements:
                href = element.get('href', '')
                title = element.get_text().strip()

                if href and title:
                    full_url = urljoin(self.base_url, href)
                    links.append({
                        'url': full_url,
                        'type': 'lesson_link',
                        'title': title
                    })

        return links

    def _extract_videos_from_data(self, data: Dict) -> List[Dict]:
        """Extract video URLs from parsed data"""
        videos = []

        def find_videos(obj, path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    # Look for video-related keys
                    if any(keyword in key.lower() for keyword in ['video', 'stream', 'url', 'media', 'content']):
                        if isinstance(value, str):
                            # Check if it's a video URL
                            if any(format in value for format in ['.mp4', '.m3u8', '.webm', 'http']):
                                videos.append({
                                    'url': value,
                                    'type': 'video',
                                    'format': self._detect_format(value),
                                    'path': path + '.' + key,
                                    'title': self._extract_title_from_path(path + '.' + key)
                                })
                    find_videos(value, path + '.' + key if path else key)
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    find_videos(item, f"{path}[{i}]")

        find_videos(data)
        return videos

    def _detect_format(self, url: str) -> str:
        """Detect video format from URL"""
        if '.mp4' in url:
            return 'mp4'
        elif '.m3u8' in url:
            return 'hls'
        elif '.webm' in url:
            return 'webm'
        else:
            return 'unknown'

    def _detect_video_platform(self, url: str) -> str:
        """Detect video platform from URL"""
        if 'youtube.com' in url or 'youtu.be' in url:
            return 'youtube'
        elif 'vimeo.com' in url:
            return 'vimeo'
        elif 'wistia.com' in url:
            return 'wistia'
        else:
            return 'unknown'

    def _extract_title_from_path(self, path: str) -> str:
        """Extract a readable title from data path"""
        # Try to extract title-like information from the path
        parts = path.split('.')
        for part in parts:
            if any(keyword in part.lower() for keyword in ['title', 'name', 'label']):
                return part
        return "Unknown"

    def _download_content(self, content: List[Dict]) -> int:
        """Download all found content"""
        if not content:
            logger.warning("No content to download")
            return 0

        # Create main course directory
        course_dir = self.output_dir / "Claude_Code_in_Action"
        course_dir.mkdir(exist_ok=True)

        # Save metadata
        metadata_file = course_dir / "course_metadata.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(content, f, indent=2, ensure_ascii=False)

        logger.info(f"Saved metadata with {len(content)} items to {metadata_file}")

        # Download videos
        downloaded = 0
        for i, item in enumerate(content):
            logger.info(f"Processing item {i+1}/{len(content)}: {item.get('title', 'Unknown')}")

            if item.get('type') in ['video', 'iframe']:
                if self._download_single_video(item, course_dir):
                    downloaded += 1
            elif item.get('type') == 'lesson_link':
                # Scrape individual lesson page
                videos = self._scrape_lesson_page(item['url'], item['title'])
                for video in videos:
                    if self._download_single_video(video, course_dir / "lessons" / item['title']):
                        downloaded += 1

            # Add delay between downloads
            time.sleep(random.uniform(1, 3))

        return downloaded

    def _scrape_lesson_page(self, url: str, title: str) -> List[Dict]:
        """Scrape a single lesson page for videos"""
        logger.info(f"Scraping lesson page: {title}")

        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')
            content = self._extract_all_content(soup)

            logger.info(f"Found {len(content)} items in lesson: {title}")
            return content

        except Exception as e:
            logger.error(f"Error scraping lesson {title}: {e}")
            return []

    def _download_single_video(self, video_info: Dict, output_dir: Path) -> bool:
        """Download a single video using yt-dlp"""
        try:
            # Create output directory if it doesn't exist
            output_dir.mkdir(parents=True, exist_ok=True)

            # Prepare filename
            title = video_info.get('title', 'Unknown Video')
            safe_title = re.sub(r'[^\w\s-]', '', title).strip()[:50]

            # Try yt-dlp first
            cmd = [
                'yt-dlp',
                '--proxy', self.proxy_url if self.proxy_url else '',
                '--user-agent', self.session.headers['User-Agent'],
                '--referer', self.base_url,
                '--output', str(output_dir / f"{safe_title}.%(ext)s"),
                '--format', 'best[ext=mp4]/best',
                '--write-sub',
                '--write-auto-sub',
                '--sub-lang', 'en',
                '--embed-subs',
                '--no-check-certificate',
                '--restrict-filenames',
                video_info['url']
            ]

            # Remove empty proxy argument
            if not self.proxy_url:
                cmd.pop(1)
                cmd.pop(1)

            logger.info(f"Downloading: {title}")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)

            if result.returncode == 0:
                logger.info(f"✅ Successfully downloaded: {title}")
                return True
            else:
                logger.error(f"❌ Failed to download {title}: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            logger.error(f"⏰ Timeout downloading: {title}")
            return False
        except Exception as e:
            logger.error(f"❌ Error downloading {title}: {e}")
            return False

    def scrape_course(self) -> bool:
        """Main scraping method"""
        logger.info("Starting enhanced course scraping...")

        all_content = []

        # Method 1: Try Selenium for dynamic content
        selenium_content = self._scrape_with_selenium()
        all_content.extend(selenium_content)

        # Method 2: Try API endpoints
        api_content = self._fetch_lesson_data_via_api()
        all_content.extend(api_content)

        # Remove duplicates
        seen_urls = set()
        unique_content = []
        for item in all_content:
            url = item.get('url', '')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_content.append(item)

        logger.info(f"Found {len(unique_content)} unique content items")

        if not unique_content:
            logger.warning("No content found. The course might require authentication.")
            logger.info("Trying to fetch additional information...")

            # Save page source for debugging
            try:
                response = self.session.get(self.target_url, timeout=30)
                debug_file = self.output_dir / "debug_page.html"
                with open(debug_file, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                logger.info(f"Saved debug page to: {debug_file}")
            except Exception as e:
                logger.error(f"Failed to save debug page: {e}")

        # Download content
        downloaded = self._download_content(unique_content)
        logger.info(f"Downloaded {downloaded} items out of {len(unique_content)} found")

        return downloaded > 0

def main():
    """Main function"""
    proxy_url = "http://172.32.147.190:7890"

    scraper = EnhancedSkilljarVideoScraper(proxy_url=proxy_url, use_selenium=True)

    try:
        success = scraper.scrape_course()
        if success:
            print("\n✅ Course scraping completed successfully!")
            print(f"📁 Content saved to: {scraper.output_dir}")
        else:
            print("\n❌ Course scraping failed.")
            print("This might be due to:")
            print("  • Authentication required")
            print("  • Course not publicly accessible")
            print("  • Anti-bot protection")
            print("\nCheck the log file (video_scraper.log) for details.")

    except KeyboardInterrupt:
        print("\n⚠️  Scraping interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        logger.error(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()