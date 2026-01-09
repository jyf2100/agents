#!/usr/bin/env python3
"""
Skilljar Video Course Scraper
Supports proxy, anti-detection mechanisms, and comprehensive video downloading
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

class SkilljarVideoScraper:
    def __init__(self, proxy_url: str = None):
        self.base_url = "https://anthropic.skilljar.com"
        self.target_url = "https://anthropic.skilljar.com/claude-code-in-action/303233"
        self.output_dir = Path("/mnt/disk01/workspaces/worksummary/agents/08-视频课程")
        self.proxy_url = proxy_url
        self.session = requests.Session()

        # Anti-detection headers and configuration
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ]

        # Setup session with proxy and anti-detection
        self._setup_session()

    def _setup_session(self):
        """Configure session with proxy and anti-detection settings"""
        # Configure proxy if provided
        if self.proxy_url:
            self.session.proxies = {
                'http': self.proxy_url,
                'https': self.proxy_url
            }
            logger.info(f"Using proxy: {self.proxy_url}")

        # Set common headers
        self.session.headers.update({
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })

        # Rotate user agent
        self.session.headers['User-Agent'] = random.choice(self.user_agents)

    def _random_delay(self, min_seconds: float = 1.0, max_seconds: float = 3.0):
        """Add random delay to avoid detection"""
        delay = random.uniform(min_seconds, max_seconds)
        time.sleep(delay)

    def _get_page_content(self, url: str) -> Optional[BeautifulSoup]:
        """Fetch page content with anti-detection measures"""
        try:
            logger.info(f"Fetching: {url}")

            # Random delay before request
            self._random_delay()

            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            # Check if we got blocked
            if response.status_code == 403:
                logger.warning("Access forbidden - may need to adjust anti-detection measures")
                return None

            soup = BeautifulSoup(response.content, 'html.parser')
            return soup

        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None

    def _extract_video_data(self, soup: BeautifulSoup) -> List[Dict]:
        """Extract video data from the page"""
        videos = []

        # Look for script tags containing video data
        script_tags = soup.find_all('script')

        for script in script_tags:
            if script.string:
                # Look for JSON data containing video information
                json_matches = re.findall(r'window\.__INITIAL_STATE__\s*=\s*({.+?});', script.string)
                if json_matches:
                    try:
                        data = json.loads(json_matches[0])
                        videos.extend(self._parse_video_data(data))
                    except json.JSONDecodeError as e:
                        logger.error(f"Error parsing JSON data: {e}")

                # Look for other common video data patterns
                video_patterns = [
                    r'"video_url":\s*"([^"]+)"',
                    r'"streaming_url":\s*"([^"]+)"',
                    r'"hls_url":\s*"([^"]+)"',
                    r'"mp4_url":\s*"([^"]+)"'
                ]

                for pattern in video_patterns:
                    matches = re.findall(pattern, script.string)
                    for match in matches:
                        if match not in [v.get('url', '') for v in videos]:
                            videos.append({
                                'url': match,
                                'type': 'video',
                                'format': 'mp4' if 'mp4' in match else 'hls' if 'm3u8' in match else 'unknown'
                            })

        # Look for video elements in the HTML
        video_elements = soup.find_all('video')
        for video in video_elements:
            src = video.get('src') or video.find('source', {'type': 'video/mp4'})
            if src:
                videos.append({
                    'url': src,
                    'type': 'video',
                    'format': 'mp4',
                    'title': video.get('title', video.get('alt', 'Untitled'))
                })

        # Look for iframe elements (embedded videos)
        iframe_elements = soup.find_all('iframe')
        for iframe in iframe_elements:
            src = iframe.get('src', '')
            if any(domain in src for domain in ['youtube.com', 'vimeo.com', 'wistia.com']):
                videos.append({
                    'url': src,
                    'type': 'iframe',
                    'platform': self._detect_video_platform(src),
                    'title': iframe.get('title', iframe.get('alt', 'Embedded Video'))
                })

        return videos

    def _parse_video_data(self, data: Dict) -> List[Dict]:
        """Parse video data from JSON structure"""
        videos = []

        # Recursive search for video URLs
        def find_videos(obj, path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if any(keyword in key.lower() for keyword in ['video', 'stream', 'url', 'media']):
                        if isinstance(value, str) and any(format in value for format in ['.mp4', '.m3u8', 'http']):
                            videos.append({
                                'url': value,
                                'type': 'video',
                                'format': 'mp4' if '.mp4' in value else 'hls' if '.m3u8' in value else 'unknown',
                                'path': path + '.' + key
                            })
                    find_videos(value, path + '.' + key if path else key)
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    find_videos(item, f"{path}[{i}]")

        find_videos(data)
        return videos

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

    def _download_with_yt_dlp(self, video_info: Dict, course_title: str) -> bool:
        """Download video using yt-dlp with proxy support"""
        try:
            # Create course directory
            course_dir = self.output_dir / course_title
            course_dir.mkdir(exist_ok=True)

            # Prepare yt-dlp command
            cmd = [
                'yt-dlp',
                '--proxy', self.proxy_url if self.proxy_url else '',
                '--user-agent', self.session.headers['User-Agent'],
                '--referer', self.base_url,
                '--output', str(course_dir / '%(title)s.%(ext)s'),
                '--format', 'best[ext=mp4]/best',
                '--write-sub',
                '--write-auto-sub',
                '--sub-lang', 'en',
                '--embed-subs',
                '--add-header', 'Accept-Language:en-US,en;q=0.9',
                '--add-header', 'Accept-Encoding:gzip, deflate, br',
                '--no-check-certificate',
                video_info['url']
            ]

            # Remove empty proxy argument
            if not self.proxy_url:
                cmd.pop(1)
                cmd.pop(1)

            logger.info(f"Downloading video: {video_info.get('title', 'Unknown')}")
            logger.info(f"Command: {' '.join(cmd)}")

            # Execute download
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

            if result.returncode == 0:
                logger.info(f"Successfully downloaded: {video_info.get('title', 'Unknown')}")
                return True
            else:
                logger.error(f"Failed to download video: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            logger.error(f"Download timeout for: {video_info.get('title', 'Unknown')}")
            return False
        except Exception as e:
            logger.error(f"Error downloading video: {e}")
            return False

    def _download_direct_video(self, video_info: Dict, course_title: str) -> bool:
        """Download video directly using requests"""
        try:
            # Create course directory
            course_dir = self.output_dir / course_title
            course_dir.mkdir(exist_ok=True)

            # Get video filename
            video_url = video_info['url']
            video_filename = f"video_{hash(video_url) % 1000000}.mp4"
            if video_info.get('title'):
                safe_title = re.sub(r'[^\w\s-]', '', video_info['title']).strip()
                video_filename = f"{safe_title}.mp4"

            video_path = course_dir / video_filename

            logger.info(f"Downloading video: {video_info.get('title', 'Unknown')}")

            # Download with streaming
            response = self.session.get(video_url, stream=True, timeout=30)
            response.raise_for_status()

            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0

            with open(video_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)

                        # Progress logging
                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            logger.info(f"Progress: {progress:.1f}%")

            logger.info(f"Successfully downloaded: {video_filename}")
            return True

        except Exception as e:
            logger.error(f"Error downloading video directly: {e}")
            return False

    def scrape_course(self):
        """Main method to scrape the course"""
        logger.info("Starting course scraping...")

        # Check if yt-dlp is available
        yt_dlp_available = False
        try:
            subprocess.run(['yt-dlp', '--version'], capture_output=True, check=True)
            yt_dlp_available = True
            logger.info("yt-dlp is available")
        except (subprocess.CalledProcessError, FileNotFoundError):
            logger.warning("yt-dlp not found, will use direct download")

        # Fetch the main page
        soup = self._get_page_content(self.target_url)
        if not soup:
            logger.error("Failed to fetch main page")
            return False

        # Extract course title
        course_title = soup.find('title')
        course_title = course_title.get_text().strip() if course_title else "Claude_Code_in_Action"
        course_title = re.sub(r'[^\w\s-]', '', course_title).strip()

        logger.info(f"Course title: {course_title}")

        # Extract video data
        videos = self._extract_video_data(soup)
        logger.info(f"Found {len(videos)} videos")

        if not videos:
            logger.warning("No videos found on the page")
            # Try to find course chapters/lessons
            self._explore_course_structure(soup)
            return False

        # Download videos
        success_count = 0
        for i, video in enumerate(videos):
            logger.info(f"Processing video {i+1}/{len(videos)}")

            # Add delay between downloads
            if i > 0:
                self._random_delay(2, 5)

            # Try yt-dlp first for embedded videos
            if video.get('type') == 'iframe' or (yt_dlp_available and video.get('format') in ['hls', 'unknown']):
                if self._download_with_yt_dlp(video, course_title):
                    success_count += 1
                elif video.get('url', '').startswith('http'):
                    # Fallback to direct download
                    if self._download_direct_video(video, course_title):
                        success_count += 1
            else:
                # Direct download for simple MP4 URLs
                if self._download_direct_video(video, course_title):
                    success_count += 1

        logger.info(f"Download complete: {success_count}/{len(videos)} videos downloaded")
        return success_count > 0

    def _explore_course_structure(self, soup: BeautifulSoup):
        """Explore course structure to find additional pages with videos"""
        logger.info("Exploring course structure...")

        # Look for lesson/chapter links
        links = soup.find_all('a', href=True)

        course_links = []
        for link in links:
            href = link.get('href', '')
            if any(pattern in href for pattern in ['/lesson', '/chapter', '/video', '/watch']):
                full_url = urljoin(self.base_url, href)
                course_links.append({
                    'url': full_url,
                    'title': link.get_text().strip()
                })

        logger.info(f"Found {len(course_links)} additional course pages")

        # Explore each link
        for link_info in course_links[:5]:  # Limit to first 5 to avoid overloading
            self._random_delay(3, 7)

            page_soup = self._get_page_content(link_info['url'])
            if page_soup:
                videos = self._extract_video_data(page_soup)
                if videos:
                    logger.info(f"Found {len(videos)} videos in: {link_info['title']}")
                    # Download videos from this page
                    for video in videos:
                        self._random_delay(1, 3)
                        if self._download_direct_video(video, link_info['title']):
                            logger.info(f"Downloaded from: {link_info['title']}")

def main():
    """Main function"""
    proxy_url = "http://172.32.147.190:7890"

    scraper = SkilljarVideoScraper(proxy_url=proxy_url)

    try:
        success = scraper.scrape_course()
        if success:
            print("✅ Course scraping completed successfully!")
        else:
            print("❌ Course scraping failed. Check the log file for details.")

    except KeyboardInterrupt:
        print("\n⚠️  Scraping interrupted by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        logger.error(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()