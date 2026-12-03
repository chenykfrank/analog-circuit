"""Build GitHub Pages from the lecture source and confirmed topic outline (stdlib only)."""
from pathlib import Path
import html
import json
import shutil

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
OUT.mkdir(exist_ok=True)
outline = json.loads((ROOT / 'topic-outline.json').read_text(encoding='utf-8'))
modules = outline['modules']
esc = html.escape
repo = 'https://github.com/chenykfrank/analog-circuit'
lesson_path = 'lecture-notes/01-semiconductor-basics.html'

def number_range(topic):
    ns = topic['lecture_numbers']
    return ns[0] if len(ns) == 1 else ns[0] + '–' + ns[-1]

def sidebar(prefix, lesson):
    result = f'<aside id="sidebar" class="sidebar" aria-label="课程导航"><a class="brand" href="{prefix}index.html">analog<span> / </span>circuit</a><p class="brand-sub">CALTECH EE114 · STUDY NOTES</p><a class="nav-home" href="{prefix}index.html">课程首页与完整目录</a>'
    for i, module in enumerate(modules):
        result += '<details' + (' open' if i == 0 else '') + '><summary>' + esc(module['title']) + '</summary><ul>'
        for topic in module['topics']:
            title = f"{topic['number']:02d} · {esc(topic['title'])}"
            if topic['number'] == 1:
                result += f'<li class="current"><a href="{prefix}{lesson_path}"' + (' aria-current="page"' if lesson else '') + f'>{title}</a><small>{number_range(topic)} · 已整理</small></li>'
            else:
                result += f'<li><span class="pending">{title}</span><small>{number_range(topic)} · 待整理</small></li>'
        result += '</ul></details>'
    return result + f'<p class="foot">Ali Hajimiri · 2019 课程<br><a href="https://chic.caltech.edu/links/">官方讲义</a> · <a href="{repo}">GitHub 仓库</a></p></aside>'

def page(title, body, prefix='', lesson=False):
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} · Analog Circuit Notes</title><meta name="description" content="Caltech EE114 模拟电路设计中文学习笔记：以 Ali Hajimiri 的书稿为主，按 2019 视频课程主题整理。"><meta name="theme-color" content="#315bd6"><link rel="stylesheet" href="{prefix}assets/style.css"><script defer src="{prefix}assets/site.js"></script></head><body><a class="skip" href="#main">跳转到正文</a><header class="mobile-header"><a href="{prefix}index.html">analog / circuit</a><button id="menu-toggle" aria-controls="sidebar" aria-expanded="false">课程目录</button></header>{sidebar(prefix, lesson)}<main id="main" class="{'lesson' if lesson else 'home'}"><div class="topline"><span><a href="{prefix}index.html">EE114 学习笔记</a> / {'主题 01' if lesson else '课程首页'}</span><a href="{repo}">GitHub</a></div>{body}<footer>个人学习笔记 · 非 Caltech 官方网站 · 讲义版权归原作者所有<br>基于书稿整理，保留来源、适用条件与学习练习。</footer></main></body></html>'''

home = '''<header class="hero"><p class="eyebrow">CALTECH · EE114 · ALI HAJIMIRI</p><h1>Analog Circuit Design<br>模拟电路设计学习笔记</h1><p class="lead">理解器件背后的物理，建立面向设计的电路直觉。以 <cite>Analog: Inexact Science, Vibrant Art</cite> 为讲义，按 2019 年视频课程合并主题、整理推导与练习。</p><div class="actions"><a class="button" href="lecture-notes/01-semiconductor-basics.html">开始阅读首篇笔记</a><a class="button secondary" href="https://chic.caltech.edu/links/">官方讲义</a><a href="https://www.youtube.com/playlist?list=PLc7Gz02Znph-c2-ssFpRrzYwbzplXfXUT">课程视频合集</a></div></header><div class="stats"><div><strong>2 / 89</strong><span>已整理主课</span></div><div><strong>1 / 55</strong><span>已完成主题</span></div><div><strong>8</strong><span>课程模块</span></div></div><section class="feature"><div><span class="pill">首篇笔记 · 101N + 102N</span><h2>半导体基础：能带、载流子与掺杂</h2><p class="lead">电子为什么能导电？掺杂如何改变载流子浓度？<br>从能带图出发，用公式与交互实验建立第一层直觉。</p><div class="meta"><span>概念与公式</span><span>掺杂小实验</span><span>例题与自测</span></div></div><a class="button" href="lecture-notes/01-semiconductor-basics.html">阅读主题 01</a></section><section id="curriculum"><div class="section-title"><h2>课程目录</h2><p>同一主题的连续视频已合并 · 其余正文待整理</p></div><label for="catalog-search">查找主题或视频编号</label><input id="catalog-search" type="search" placeholder="例如：差分、Miller、101N" autocomplete="off"><p id="search-status" class="small" role="status"></p>'''
for i, module in enumerate(modules):
    home += '<details class="catalog"' + (' open' if i == 0 else '') + f'><summary>{esc(module["title"])} · {len(module["topics"])} 个主题</summary><ul>'
    for topic in module['topics']:
        content = esc(topic['title'])
        if topic['number'] == 1:
            content = f'<a href="{lesson_path}">{content}</a><small>已整理 · 可阅读</small>'
        else:
            content += '<small>待整理</small>'
        home += f'<li><span class="num">{topic["number"]:02d}</span><div>{content}</div><span class="range">{number_range(topic)}</span></li>'
    home += '</ul></details>'
home += '</section><section><h2>怎样使用这份笔记</h2><p>先阅读主题笔记，再对照书稿与视频；用例题检查公式的条件，通过自测确认概念。完整目录已保留，本次正文仅覆盖 101N–102N。</p><p class="small">书稿目前并未覆盖全部视频主题。后续遇到缺失内容会明确标注来源。本项目只发布自行整理的学习笔记，不转载原书 PDF。</p></section>'
(OUT / 'index.html').write_text(page('课程首页', home), encoding='utf-8')
(OUT / 'lecture-notes').mkdir(exist_ok=True)
(OUT / lesson_path).write_text(page('半导体基础：101N–102N', (ROOT / lesson_path).read_text(encoding='utf-8'), '../', True), encoding='utf-8')
shutil.copytree(ROOT / 'assets', OUT / 'assets', dirs_exist_ok=True)
(OUT / '.nojekyll').touch()
print('Built 2 pages; 55 topics; 101N–102N content only.')
