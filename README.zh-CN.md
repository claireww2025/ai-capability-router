# AI Capability Router

一个可移植的 AI Skill，用于在 Claude、Cursor、OpenClaw、Hermes、Codex 等 Agent 工具中，安全地选择和管理 AI 能力。

它帮助你回答：

- 当前任务应该用哪个已安装的 skill / 工具？
- 这个 GitHub skill 是否足够安全，可以安装吗？
- 哪些能力有用、有风险、或没必要保留？
- 如何整理自己的 AI skill 清单？

> English version: [README.md](README.md)

## 这是什么

这是一个 **路由与安全审查 Skill**。

它不会自动执行代码、安装工具、登录账号、抓取平台或修改文件。它帮助 AI Agent 基于你的 skill 清单进行推理，并给出安全的使用顺序建议。

## 目录结构

```text
ai-capability-router/
├── SKILL.md
├── README.md
├── README.zh-CN.md
├── LICENSE
├── .gitignore
├── templates/
│   ├── skills_inventory.template.yaml
│   └── skill-risk.template.yaml
├── examples/
│   ├── skills_inventory.example.yaml
│   └── task_request_examples.md
├── scripts/
│   └── score_risk.py
└── docs/
    └── safety_policy.md
```

## 如何安装

### Claude / Claude Code 风格

将整个 `ai-capability-router` 文件夹复制到你的 skills 目录，例如：

```bash
mkdir -p ~/.claude/skills
cp -R ai-capability-router ~/.claude/skills/
```

### Cursor / OpenClaw / Hermes / 其他 Agent

将该文件夹放入对应工具的 skills 目录，或通过你的 skill 管理器导入。

本 Skill 刻意保持平台无关，核心文件是 `SKILL.md`。

## 如何使用

示例提示词：

```text
请使用 AI Capability Router。任务：我要检查我的旅游网站上线前有没有问题。请根据我的 skills_inventory 推荐已有工具，并标注风险。
```

```text
请使用 AI Capability Router。这个 GitHub 项目我是否应该安装？请做来源、效果、风险审查。
```

```text
请使用 AI Capability Router。我要把一篇长文章变成小红书图文和公众号文章，已有 skills 里应该用哪些？
```

更多示例见 [examples/task_request_examples.md](examples/task_request_examples.md)。

## 推荐工作流

1. 维护一份 `skills_inventory.yaml` 记录你的能力清单。
2. 对高风险 skill，补充 `skill-risk.yaml`。
3. 在安装或使用工具前，先让 AI Agent 调用本 Skill。
4. 对高风险建议，一律视为「需要人工确认后再执行」。

## 安全发布到 GitHub

本仓库作为模板 Skill 可以安全公开，但不要提交个人/私有配置。

建议公开的内容：

- `SKILL.md`
- `README.md` / `README.zh-CN.md`
- `LICENSE`
- `.gitignore`
- `templates/`
- `examples/`
- `scripts/`
- `docs/`

**不要** 提交：

- 真实的 `skills_inventory.yaml`
- 针对私有工具的真实 `skill-risk.yaml`
- API Key、Token、Cookie、密码或 `.env` 文件
- 私有项目路径、业务 SOP、客户数据或个人 prompt
- 涉及登录、发帖、支付、邮件等账号自动化细节

仓库内的 `.gitignore` 已覆盖常见密钥、本地清单、数据库、日志和临时文件。

## 许可证

本项目采用 MIT License，详见 `LICENSE`。

## 安全原则

- 来源很重要：官方工具通常比未知第三方项目更安全。
- 能力边界很重要：纯文本 skill 与可执行脚本的 skill 风险不同。
- 敏感操作必须确认：登录、发帖、支付、邮件、爬取、本地文件访问、API Key、长期记忆等。
- 不要什么都装：优先复用已有能力。
