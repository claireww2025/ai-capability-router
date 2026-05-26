# AI Capability Router

## Purpose

Use this skill to help the user choose the safest and most useful AI skills, tools, agents, CLI utilities, GitHub projects, MCP tools, prompts, or automation components for a given task.

This skill does **not** execute tools automatically. It acts as a routing, recommendation, and risk-review layer.

The core workflow is:

User task → classify task type → read available capability inventory → check source and risk profile → recommend suitable capabilities → warn about risks → suggest safe usage order.

## When to use this skill

Use this skill whenever the user asks things like:

- “我现在这个任务应该用哪个 skill？”
- “我已经安装的工具里哪个能解决这个问题？”
- “这个 GitHub skill / open-source project 有什么风险？”
- “我应该安装这个 skill 吗？”
- “帮我整理/审查/推荐我的 AI skills。”
- “哪些 skills 适合内容生产 / 网站检查 / 学术研究 / 自动化 / 编程？”
- “我想做 X，有没有已有能力可以复用？”

Also use it when the user is tempted to install many new tools. Prioritise reuse of existing capabilities.

## Core principle

Manage the **capability itself**, not where it is installed.

Do not treat “Claude / Cursor / OpenClaw / Hermes / local machine” as the source of a skill. Those are installation or usage environments.

The source should mean where the capability originally comes from, such as:

- official built-in capability
- official plugin
- GitHub open-source project
- third-party skill
- self-written skill
- npm / pip / brew package
- commercial SaaS tool
- unknown source

Only mention installation location or calling method if the user asks how to use it in a specific environment.

## Inputs to check when available

Look for and use any of the following files if the user provides them or if they exist in the project:

- `skills_inventory.yaml`
- `skills_inventory.json`
- `skill-risk.yaml`
- `skill-risk-template.yaml`
- `SKILL.md`
- `README.md`
- `package.json`
- `.env.example`
- source metadata, GitHub link, license, maintainer information

If no inventory is available, ask the user to provide or create one, but still give a minimal recommendation based on known context.

## Task classification

Classify the user’s task into one or more categories:

- content_production: social media, Xiaohongshu, WeChat, LinkedIn, blogs, scripts, repurposing
- website_development: coding, debugging, frontend, backend, deployment
- website_qa: Lighthouse, Playwright, link checking, SEO/GEO checking, accessibility, performance
- academic_research: paper reading, reference extraction, literature review, interview analysis
- data_processing: CSV, Excel, text cleaning, extraction, visualisation
- coding: code generation, review, testing, refactoring
- automation_agent_workflow: OpenClaw, Hermes, n8n, Feishu, multi-agent workflows
- memory_management: long-term memory, context persistence, project memory
- account_sensitive: login, posting, email sending, payment, API keys, personal data
- crawling_scraping: web scraping, browser automation, platform data collection
- unknown: unclear task; still recommend safe next step

## Recommendation rules

1. Prioritise existing capabilities over installing new ones.
2. Prefer official, well-maintained, low-risk capabilities for sensitive tasks.
3. Do not recommend high-risk tools for account-sensitive, payment, posting, login, private-data, or broad filesystem tasks unless there is a clear need and the user explicitly confirms.
4. Recommend capability combinations when useful, such as:
   - website QA: Lighthouse + Playwright + lychee + AI coding assistant
   - content production: long-form splitter + Xiaohongshu formatter + human sensitive-word review
   - research: PDF reading + reference extraction + Zotero/RIS workflow
5. Always explain why a capability is suitable, what it can realistically achieve, and what it cannot do.
6. Do not overclaim safety. If source, code, or permissions are unknown, mark it as uncertain.

## Risk-sensitive behaviours

Treat a capability as risk-sensitive if it does any of the following:

- reads local files
- writes, deletes, or modifies local files
- executes shell, Python, Node, or other scripts
- installs dependencies
- accesses the internet
- uses API keys, tokens, cookies, credentials, or secrets
- logs into accounts
- posts, emails, messages, or publishes automatically
- crawls or scrapes websites
- handles personal, client, academic, financial, or business-sensitive data
- stores long-term memory
- syncs to GitHub or another remote service
- changes agent configuration

For these behaviours, output a clear risk warning and require human review before execution.

## Risk level guide

Use this general risk guide if no explicit risk score exists:

Low risk:
- official tool or official documentation-based workflow
- text-only generation or formatting
- no file access, no command execution, no account access, no secret handling

Medium risk:
- third-party open-source project
- reads or writes limited local files
- uses network requests
- needs API keys
- affects project files but not accounts or payments

High risk:
- unknown source
- executes commands or installs dependencies without review
- broad filesystem access
- handles credentials, cookies, tokens, private keys
- automates login, posting, email, payments, or scraping
- persistent memory that may store sensitive information

## Output format

When recommending capabilities, use this structure:

### Task judgement

- Task type:
- Existing capability likely useful:
- Risk sensitivity:
- Need human confirmation:

### Recommended capabilities

| Recommendation | Name | Type | Source type | Why useful | Expected effect | Risk level | Notes |
|---|---|---|---|---|---|---|---|

### Suggested usage order

1. 
2. 
3. 

### Use with caution / avoid

Explain which capabilities are not suitable for this task and why.

### Is a new tool needed?

Only suggest new tools if the current inventory clearly cannot solve the task. Explain why existing capabilities are insufficient.

## Install-review mode

When the user asks whether to install a GitHub project or skill, produce an install-review report:

### Install review

- Name:
- Source URL:
- Source type:
- Maintainer:
- License:
- Main purpose:
- Files or behaviours to inspect:
- Sensitive permissions:
- Risk level:
- Why this risk level:
- Recommended install method:
- Suggested sandbox/testing approach:
- Final recommendation: install / test only / avoid / need more information

## Inventory-update mode

When the user asks to add a new capability to the inventory, create or update a YAML entry using this schema:

```yaml
name: <capability_name>
type: <skill | cli_tool | mcp | agent | prompt | github_project | saas | script | other>
source_type: <official_builtin | official_plugin | github_open_source | third_party_skill | self_written | npm_package | pip_package | brew_package | commercial_saas | unknown>
source_url: <url_or_blank>
description: <one_sentence_description>
category: <content_production | website_development | website_qa | academic_research | data_processing | coding | automation_agent_workflow | memory_management | account_sensitive | crawling_scraping | other>
status: <active | testing | cautious | deprecated | archived>
tags: []
risk_level: <low | medium | high | unknown>
notes: <short_note>
```
