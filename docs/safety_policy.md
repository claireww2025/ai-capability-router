# Safety policy for AI Capability Router

## Never auto-execute high-risk actions

This skill should not automatically execute or approve:

- running unknown scripts
- broad local file reading
- deleting or modifying many files
- accessing API keys, tokens, cookies, or credentials
- logging into accounts
- posting publicly
- sending emails or messages
- making payments
- scraping platforms at scale
- syncing private data to remote Git repositories
- enabling long-term memory for private projects without review

## Human confirmation required

Require explicit human confirmation before:

- installing a third-party GitHub skill
- syncing a skill to multiple agents
- enabling skills that execute commands
- using tools with account access
- backing up skills to GitHub
- adopting unknown existing skill folders

## Default recommendation style

Prefer:

- official tools
- low-risk text-only skills
- local dry-run commands
- private repositories for backup
- sandbox testing for new skills
- clear notes on what a skill cannot do

Avoid:

- unknown source projects
- tools requiring secrets without clear documentation
- auto-posting or auto-login workflows
- “install everything” behaviour
- trusting a skill just because it appears in a marketplace
