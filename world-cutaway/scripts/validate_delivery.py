"""Check the files and text constraints of one finished issue."""
import hashlib
import json
import re
import sys
from pathlib import Path

from PIL import Image


def validate(folder):
    docs = [
        "发布文案.md", "选题判断.md", "六页内容策划.md",
        "事实核查与来源.md", "预览联系表.png", "生成日志.json",
    ]
    images = [f"{i:02}.png" for i in range(1, 7)]
    for name in docs + images:
        path = folder / name
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"缺少或为空: {name}")
    json.loads((folder / "生成日志.json").read_text(encoding="utf-8-sig"))
    with Image.open(folder / "预览联系表.png") as preview:
        preview.load()
    caption = (folder / "发布文案.md").read_text(encoding="utf-8-sig")
    match = re.fullmatch(
        r"# 发布标题\n([^\n]+)\n+## 简介／正文\n(.*?)\n+## 话题标签\n(.*)",
        caption.strip(), flags=re.S,
    )
    if not match:
        raise ValueError("发布文案须使用模板的三个标题")
    title, body, tags = match.groups()
    body_count = len(re.sub(r"\s|\*\*", "", body))
    tag_count = len(re.findall(r"(?:^|\s)#[^\s#]+", tags))
    if not (title.strip() and len(title) <= 20 and 600 <= body_count <= 800 and 5 <= tag_count <= 8):
        raise ValueError(f"文案规格不符: 标题 {len(title)} / 正文 {body_count} / 标签 {tag_count}")
    sizes = {}
    hashes = set()
    for name in images:
        path = folder / name
        with Image.open(path) as image:
            image.load()
            width, height = image.size
            if image.format != "PNG" or width * 4 != height * 3:
                raise ValueError(f"必须是 3:4 PNG: {name} {width}x{height}")
        sizes[name] = [width, height]
        hashes.add(hashlib.sha256(path.read_bytes()).hexdigest())
    if len(hashes) != 6:
        raise ValueError("六张图包含重复文件")
    return {
        "title_characters": len(title),
        "body_characters": body_count,
        "tags": tag_count,
        "file_sizes_px": sizes,
        "files_below_target": [name for name, (w, h) in sizes.items() if w < 1200 or h < 1600],
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法: python validate_delivery.py <当期目录>")
    try:
        print(json.dumps(validate(Path(sys.argv[1])), ensure_ascii=False, indent=2))
    except (ValueError, OSError) as error:
        sys.exit(str(error))


