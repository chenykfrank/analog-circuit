# Analog Circuit Design — Caltech EE114

中文学习笔记，依据 Ali Hajimiri 的 *Analog: Inexact Science, Vibrant Art*（Draft 1/2023），按 2019 视频课程主题组织。非 Caltech 官方网站。

- 网站：https://chenykfrank.github.io/analog-circuit/
- 官方讲义：https://chic.caltech.edu/links/
- 视频合集：https://www.youtube.com/playlist?list=PLc7Gz02Znph-c2-ssFpRrzYwbzplXfXUT

## 当前范围

8 个模块、55 个主题的目录。正文仅完成 **101N–102N**，合并为“半导体基础：能带、载流子与掺杂”。其余内容等待审核后继续。

## 文件结构

- `lecture-notes/`：笔记正文源文件；每个主题一篇，合并相关视频。
- `topic-outline.json`：已确认的课程目录。
- `playlist-videos.json`：官方播放列表标题与视频 ID。
- `assets/`：样式与交互脚本。
- `build.py`：使用 Python 标准库构建网站。
- `docs/`：GitHub Pages 发布目录，生成后提交。

## 本地构建

```sh
python build.py
python -m http.server 8000 --directory docs
```

打开 http://localhost:8000 。修改源文件后重新运行构建，再提交源文件和 `docs/`。GitHub Pages 从 `main` 分支的 `/docs` 发布。

正文公式使用 HTML 上下标，不依赖外部数学渲染服务。交互实验演示热平衡、非简并、完全电离模型；具体假设见正文。没有 JavaScript 时仍可阅读正文与展开原生目录。

## 来源与版权

书稿仅供个人使用，不允许二次网站转载。本仓库不包含原书 PDF、扫描页或分割后的原文讲义。笔记以自行编写的解释、示意图、计算例题为主，标明书稿章节和视频来源；并非逐字译文或完整视频转录。

网站的信息结构参考 https://qihongruan.github.io/cs336/ ，代码与正文独立编写。
