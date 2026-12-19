"""
批量重命名图片：把文件夹里的图片按名字排序，改名为 trip_001.jpg 这种格式。
用法:python3 rename.py
"""

from pathlib import Path

EXTS = {'.jpg', '.jpeg', '.png'}


def batch_rename(folder, dry_run=True):
    d = Path(folder)

    pics = []
    for p in d.iterdir():
        if p.name.startswith('trip_'):
            continue
        if p.suffix.lower() in EXTS:
            pics.append(p)
    pics.sort()

    for i, p in enumerate(pics, start = 1):
        new_name = f'trip_{i:03d}{p.suffix.lower()}'
        new_path = d / new_name

        if dry_run:
            print('[预览]', p.name, '->', new_name)
        else:
            if new_path.exists():
                print('[跳过] 目标已存在:', new_path)
                continue
            p.rename(new_path)
            print('[已改]', p.name, '->', new_name)


if __name__ == '__main__':
    batch_rename('photos', dry_run=False)