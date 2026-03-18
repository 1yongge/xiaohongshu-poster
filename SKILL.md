---
name: xiaohongshu-poster
description: Automate posting articles to Xiaohongshu (小红书) via browser automation. Use when user wants to publish content to Xiaohongshu platform, create posts, upload articles, or manage Xiaohongshu content publishing.
---

# Xiaohongshu Poster

Automate posting long-form articles to Xiaohongshu (小红书) using browser automation.

## Capabilities

- Login to Xiaohongshu Creator Platform
- Create and publish long-form articles (长文)
- Add titles, content, topics/tags
- Select cover templates
- Publish with proper formatting

## Prerequisites

- Active Xiaohongshu account
- Browser automation available (browser tool)
- Logged in to creator.xiaohongshu.com

## Workflow

### 1. Navigate to Creator Platform

```
https://creator.xiaohongshu.com/publish/publish?source=official&from=tab_switch&target=article
```

### 2. Create New Article

1. Click "新的创作" (New Creation) or "写长文" (Write Long Article)
2. Enter title in the title field (max 64 chars)
3. Enter article content in the body editor

### 3. Format Content

- Use emojis for visual appeal
- Structure with clear sections
- Add bullet points and numbered lists
- Include relevant hashtags

### 4. One-Click Formatting

Click "一键排版" (One-click formatting) to:
- Auto-format content into pages
- Generate cover suggestions
- Apply visual templates

### 5. Select Cover Template

Choose from available templates:
- 清晰明朗 (Clear and Bright) - Recommended for tutorials
- 简约基础 (Simple Basic)
- 黑白极简 (Black and White Minimal)
- 轻感明快 (Light and Cheerful)
- 黄昏手稿 (Dusk Manuscript)
- And more...

### 6. Add Topics

Click "话题" (Topics) button to add relevant hashtags:
- Select from suggested topics
- Or type custom topics
- Popular topics increase visibility

### 7. Final Settings

- Add description in the description field
- Set visibility (public/private)
- Enable/disable comments and interactions

### 8. Publish

Click "发布" (Publish) button to publish the article.

## Content Guidelines

### Title Best Practices
- Keep under 64 characters
- Use emojis to attract attention
- Include keywords for searchability
- Make it descriptive and engaging

### Article Structure
```
Introduction (hook the reader)
├── Section 1: Overview/Preparation
├── Section 2: Main Content/Steps
├── Section 3: Tips & Tricks
└── Conclusion + Call to action
```

### Formatting Tips
- Use section headers with emojis
- Keep paragraphs short (2-3 sentences)
- Use bullet points for lists
- Include numbers for steps
- Add relevant hashtags at the end

## Example Article Template

**Title:** 新手必看！XXX全攻略，自己就能搞定💪

**Content:**
```
姐妹们，XXX真的不难！今天分享我自己动手做XXX的经验，省了几百块～

🛠️ 准备工作
• 工具A
• 工具B
• 工具C

📍 关键步骤
1️⃣ 第一步
2️⃣ 第二步
3️⃣ 第三步

💡 小贴士
✓ 提示1
✓ 提示2

💰 费用参考
• 材料费：XXX元
• 人工费：XXX元

自己动手真的很有成就感！有问题评论区问我～

#话题1 #话题2 #话题3
```

## Common Issues

### Login Required
If not logged in, the page will show login prompt. User must log in manually first.

### Draft Auto-Save
Xiaohongshu auto-saves drafts. If interrupted, check "草稿箱" (Drafts) to recover.

### Content Too Long
Long articles are split into multiple pages automatically by the formatting tool.

## Security Notes

- Never share Xiaohongshu credentials
- Browser session must be authenticated
- Drafts are stored locally in browser
