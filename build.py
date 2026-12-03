"""Generate the static course index and typeset lecture notes for GitHub Pages."""
from pathlib import Path
from html import escape
import json
import shutil

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
LESSON = Path("lecture-notes/01-semiconductor-basics.html")


def page(title, body, prefix=""):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} · Caltech EE114</title>
  <link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body><main>
{body}
</main></body>
</html>
"""


def course_index(outline):
    parts = ['''<header>
  <p class="meta">Caltech EE114 · Ali Hajimiri · 2019</p>
  <h1>模拟电路设计讲义</h1>
  <p>Analog Circuit Design</p>
</header>''',
        f'<p><a href="{escape(outline["source_page"])}">书稿</a> · '
        f'<a href="{escape(outline["playlist_url"])}">课程视频</a> · '
        '<a href="https://github.com/chenykfrank/analog-circuit">GitHub</a></p>',
        '<p id="curriculum">课程目录按主题排列。已整理的讲义可点击阅读。</p>']
    for module in outline["modules"]:
        topics = module["topics"]
        parts.append(f'<section><h2>{escape(module["title"])}</h2>')
        parts.append(f'<ol start="{topics[0]["number"]}">')
        for topic in topics:
            title = escape(topic["title"])
            if topic["number"] == 1:
                title = f'<a href="{LESSON.as_posix()}">{title}</a>'
            lectures = topic["lecture_numbers"]
            span = lectures[0] if len(lectures) == 1 else f"{lectures[0]}–{lectures[-1]}"
            parts.append(f'<li>{title}<span class="range">{escape(span)}</span></li>')
        parts.append("</ol></section>")
    return "\n".join(parts)


def build():
    outline = json.loads((ROOT / "topic-outline.json").read_text(encoding="utf-8"))
    (OUT / LESSON.parent).mkdir(parents=True, exist_ok=True)
    (OUT / "assets").mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "assets/style.css", OUT / "assets/style.css")
    shutil.copytree(ROOT / "assets/l1", OUT / "assets/l1", dirs_exist_ok=True)
    (OUT / ".nojekyll").touch()
    (OUT / "index.html").write_text(page("课程目录", course_index(outline)), encoding="utf-8")
    body = (ROOT / LESSON).read_text(encoding="utf-8")
    (OUT / LESSON).write_text(page("第一讲 · 半导体材料", body, "../"), encoding="utf-8")


if __name__ == "__main__":
    build()
