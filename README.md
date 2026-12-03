# Analog Circuit Design — Caltech EE114

中文学习笔记，依据 Ali Hajimiri 的 *Analog: Inexact Science, Vibrant Art*（Draft 1/2023），按 2019 视频课程主题组织。非 Caltech 官方网站。

- 网站：https://chenykfrank.github.io/analog-circuit/
- 官方讲义：https://chic.caltech.edu/links/
- 视频合集：https://www.youtube.com/playlist?list=PLc7Gz02Znph-c2-ssFpRrzYwbzplXfXUT

## 当前范围

目录含 8 个模块、55 个主题。第一讲《固态基础》依据三页手写稿 *L1 Basic Solid State* 整理，列于 101N–102N 条目下。

## 文件结构

- `lecture-notes/`：笔记正文源文件；每个主题一篇，合并相关视频。
- `topic-outline.json`：已确认的课程目录。
- `playlist-videos.json`：官方播放列表标题与视频 ID。
- `assets/`：静态讲义样式及重绘的插图。
- `build.py`：使用 Python 标准库构建网站。
- `docs/`：GitHub Pages 发布目录，生成后提交。

## 本地构建

```sh
python build.py
python -m http.server 8000 --directory docs
```

打开 http://localhost:8000 。修改源文件后重新运行构建，再提交源文件和 `docs/`。GitHub Pages 从 `main` 分支的 `/docs` 发布。

课程目录和讲义为静态页面，可直接打印。第一讲三节依次对应手写稿三页。

## 来源与版权

讲义以中文概述书稿内容，附官方书稿及视频链接。原书 PDF 仅供个人使用，请从作者网站获取。

网站的信息结构参考 https://qihongruan.github.io/cs336/ ，代码与正文独立编写。
