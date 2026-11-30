# 博客（GitHub Pages）

**线上地址：https://kyoukawa.is-a.dev**

纯静态站，用 GitHub Pages 自带 Jekyll 构建，主题 minimal-mistakes。写 Markdown，push 上去就发布。

## 日常

```bash
cd C:\Users\chuan\gh-blog

python newpost.py 标题 随笔          # 起一篇（自动生成 _posts/2026-12-01-标题.md 并打开）
# …写…
双击 deploy.bat                      # 提交 + 推送，1 分钟后自动上线
```

或者手动：

```bash
git add -A
git commit -m "post: xxx"
git push origin main
```

## 文章格式

文件名必须是 `_posts/YYYY-MM-DD-英文slug.md`，开头 frontmatter：

```markdown
---
title: 混乱
date: 2026-11-30 19:55:00 +0800
categories: [随笔]
tags: [软件复杂度, 工程]
---
```

正文就是普通 Markdown。代码块自动高亮，标题自动生成右侧目录。

## 结构

```
_config.yml      站点配置（标题、皮肤、导航开关）
_data/navigation.yml  顶部导航
_pages/          关于、归档、分类、标签
_posts/          文章
assets/css/main.scss  主题样式入口（别删）
CNAME            绑定的域名 kyoukawa.is-a.dev
```

## 注意

- 网址规则：`/:year/:month/:day/:title/`，例如 `/2026/11/30/greenspun-tenth-law/`
- **改了文章标题不会改 URL**，URL 跟文件名 slug 走，改文件名等于换链接
- 不要加 `.nojekyll`，加了 Jekyll 就不构建了，站点会变成空白
- 不要引入自定义插件（`_plugins/`），GitHub Pages 只允许白名单插件；需要的话得改用 GitHub Actions 构建
