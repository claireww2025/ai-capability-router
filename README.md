# AI Capability Router

A portable AI skill for safely choosing and managing AI capabilities across Claude, Cursor, OpenClaw, Hermes, Codex, and similar agent tools.

It helps you answer:

- What installed skill/tool should I use for this task?
- Is this GitHub skill safe enough to install?
- Which capabilities are useful, risky, or unnecessary?
- How should I organise my AI skill inventory?

## What this is

This is a **routing and safety-review skill**.

It does not automatically run code, install tools, log into accounts, scrape platforms, or modify files. It helps an AI agent reason over your skill inventory and recommend a safe usage order.

## Folder structure

```text
ai-capability-router/
├── SKILL.md
├── README.md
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

## How to install

### Claude / Claude Code style

Copy the whole `ai-capability-router` folder into your skills directory, for example:

```bash
mkdir -p ~/.claude/skills
cp -R ai-capability-router ~/.claude/skills/
```

### Cursor / OpenClaw / Hermes / other agents

Add the folder to the relevant skills directory for that tool, or import it through your skill manager.

This skill is intentionally platform-neutral. The important file is `SKILL.md`.

## How to use

Example prompts:

```text
Use AI Capability Router. Task: I need to check my travel website for issues before launch. Based on my skills_inventory, recommend existing tools and flag risks.
```

```text
Use AI Capability Router. Should I install this GitHub project? Review source, expected effect, and risks.
```

```text
Use AI Capability Router. I want to turn a long article into Xiaohongshu image cards and a WeChat article. Which existing skills should I use?
```

See also: [README in Chinese (简体中文)](README.zh-CN.md).

## Recommended workflow

1. Keep a `skills_inventory.yaml` file for your capabilities.
2. For higher-risk skills, add a `skill-risk.yaml` file.
3. Ask your AI agent to use this skill before installing or using a tool.
4. Treat high-risk recommendations as “manual review required”.


## Publishing to GitHub safely

This repository is safe to publish as a template skill, but keep it free of personal/private configuration.

Recommended for a public GitHub repo:

- `SKILL.md`
- `README.md`
- `LICENSE`
- `.gitignore`
- `templates/`
- `examples/`
- `scripts/`
- `docs/`

Do **not** commit:

- your real `skills_inventory.yaml`
- real `skill-risk.yaml` files for private tools
- API keys, tokens, cookies, passwords, or `.env` files
- private project paths, business SOPs, customer data, or personal prompts
- account automation details for login, posting, payment, or email workflows

The included `.gitignore` is designed to block common secrets, local inventories, databases, logs, and temporary files.

## License

This project is released under the MIT License. See `LICENSE` for details.

## Safety principles

- Source matters: official tools are generally safer than unknown third-party projects.
- Capability matters: a text-only skill is different from a skill that executes scripts.
- Sensitive operations require confirmation: login, posting, payment, email, crawling, local file access, API keys, and long-term memory.
- Do not install everything. Prefer reusing existing capabilities.
