# Yukimaro 视频制作

把动漫的角色和场景做成真人片场探班短片。这个 Codex / Claude Code 技能涵盖选题、选角、写实资产、分镜提示词、封面和发布文案，也可以单独使用其中一个阶段。

<p align="center">
  <img src="assets/fool-night-cover.jpg" alt="《フールナイト》真人化群像封面示例，五位角色站在有红白花的夜城天台上" width="460">
</p>
<p align="center"><sub>《フールナイト》非官方 AI 真人化封面示例</sub></p>

## 制作流程

1. 查看 Instagram Reels 和 TikTok 的近期内容样本，为角色安排出场顺序，再选与角色相符的日本演员或名人。
2. 用原作截图或官方背景图还原场景，制作可用于视频生成的人物设定图和写实片场图。
3. 每段固定 **6 秒**，从外机拍探班走近，举稳手机后硬切到同一支手机的前摄。
4. 封面优先参考作品的官方海报或主视觉，分别构图交付 **3:4** 和 **9:16**。
5. 整理各平台的标题和标签，将素材、封面与可复制提示词汇总到本地 `gallery.html`。

## 安装

根据使用的工具运行其中一条命令。

```bash
# Codex
git clone https://github.com/FIONN191/yukimaroai-video.git ~/.codex/skills/yukimaroai-video

# Claude Code
git clone https://github.com/FIONN191/yukimaroai-video.git ~/.claude/skills/yukimaroai-video
```

打开新会话后，指定作品名并上传已有的参考图。例如：

```text
使用 yukimaroai-video，以《フールナイト》为主题策划一条真人片场探班短片，制作人物图、场景图和封面，提供五段 6 秒视频提示词及发布文案。
```

[完整技能说明](SKILL.md) · [封面制作](references/covers.md) · [视频提示词](references/video-prompts.md)
