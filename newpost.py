#!/usr/bin/env python3
"""
起一篇新文章：在 _posts/ 下生成带 Jekyll frontmatter 的 md，并打开编辑。

用法： python newpost.py 标题 [分类] [标签1,标签2]
"""
import os
import re
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS = ROOT / "_posts"
POSTS.mkdir(exist_ok=True)


def slugify(text):
    s = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "post-" + datetime.now().strftime("%Y%m%d-%H%M")


TPL = """---
title: {title}
date: {date}
categories: [{category}]
tags: [{tags}]
---

正文从这里开始。

## 小标题

- 列表
- **加粗**、`代码`

```python
print("代码块")
```
"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    title = args[0]
    category = args[1] if len(args) > 1 else "随笔"
    tags = args[2] if len(args) > 2 else ""
    now = datetime.now()
    name = f"{now:%Y-%m-%d}-{slugify(title)}.md"
    path = POSTS / name
    if path.exists():
        print("已存在:", path)
    else:
        path.write_text(
            TPL.format(title=title, date=now.strftime("%Y-%m-%d %H:%M:%S +0800"),
                       category=category, tags=tags),
            encoding="utf-8",
        )
        print("已创建:", path)
    if "--no-open" not in sys.argv:
        try:
            os.startfile(str(path))
        except Exception:
            subprocess.run(["cmd", "/c", "start", "", str(path)], check=False)


if __name__ == "__main__":
    main()
