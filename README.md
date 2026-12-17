# JY 的博客

大模型、Agent 与生命科学交叉处的长期记录。用 GitHub Pages + Jekyll（minima 主题）发布。

**线上地址**：<https://qdljywz.github.io>

## 文章

- 2026-12-16 [2026 年 LLM 现状：进展、问题与预测](_posts/2026-12-16-llm-2026.md) — [阅读](https://qdljywz.github.io/2026/12/16/llm-2026.html)

## 目录结构

根目录只放站点运行必需的文件，写作过程中的草稿、脚本、预览、参考资料统一放在 `_work/` 下（Jekyll 不发布、也不入库）。

```
_posts/                     文章正文，文件名格式 YYYY-MM-DD-slug.md
assets/figs/                文章配图（脚本生成，勿手改）
index.md                    首页，layout: home
_config.yml                 站点配置
_work/                      工作区，不发布、不入库
  2026-llm现状/               这篇文章的草稿备份、配图脚本、本地预览
  参考/                        写作参考资料
```

## 本地重新生成配图

```powershell
python _work\2026-llm现状\make_figs.py
```

图片会覆盖 `assets/figs/` 下的同名文件。

## 发布

文章改完直接推送即可，GitHub Pages 会自动构建：

```powershell
git add -A
git commit -m "更新文章"
git push
```