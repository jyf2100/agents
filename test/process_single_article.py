#!/usr/bin/env python3
import os
import re
import shutil

article_dir = '/mnt/disk01/workspaces/worksummary/agents/02-微信公众号/Ai  Claude必备监控程序——claude-monitor'
article_title = 'Ai  Claude必备监控程序——claude-monitor'
safe_title = re.sub(r'[\\/:*?"<>|]', '_', article_title)

# 读取markdown文件
md_file = os.path.join(article_dir, 'article.md')
with open(md_file, 'r', encoding='utf-8') as f:
    md_content = f.read()

# 处理图片
img_dir = os.path.join(article_dir, 'images')
img_files = [f for f in os.listdir(img_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]

for idx, img_file in enumerate(img_files, 1):
    ext = os.path.splitext(img_file)[1]
    new_img_name = f'{safe_title}_{idx}{ext}'

    old_path = os.path.join(img_dir, img_file)
    new_path = os.path.join(img_dir, new_img_name)

    if old_path != new_path:
        shutil.move(old_path, new_path)
        print(f'重命名图片: {img_file} -> {new_img_name}')

    # 更新markdown中的图片引用
    md_content = md_content.replace(f'images/{img_file}', f'images/{new_img_name}')

# 保存更新后的内容
with open(md_file, 'w', encoding='utf-8') as f:
    f.write(md_content)

print('图片处理完成！')

# 同时更新带前缀的文件
prefixed_md_file = os.path.join(article_dir, '20251210-4391-Ai  Claude必备监控程序——claude-monitor.md')
if os.path.exists(prefixed_md_file):
    with open(prefixed_md_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    print('已更新带前缀的文件！')