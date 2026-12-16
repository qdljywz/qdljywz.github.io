# JY 的博客

大模型、Agent 与生命科学交叉处的长期记录。用 GitHub Pages + Jekyll（minima 主题）发布。

## 文章

- 2026-12-16 [2026 年 LLM 现状：进展、问题与预测](_posts/2026-12-16-llm-2026.md)

## 目录结构

```
_posts/                     文章正文，文件名格式 YYYY-MM-DD-slug.md
assets/figs/                文章配图（matplotlib 生成，勿手改）
make_figs.py                配图生成脚本，重跑会覆盖 assets/figs 下全部 PNG
_config.yml                 站点配置
```

## 本地重新生成配图

```powershell
python make_figs.py
```