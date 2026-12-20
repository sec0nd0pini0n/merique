# Toolkit

Checked on 20 December 2026. "Official" means that the maker of the product documents the connection itself. MCP is the standard that lets an AI assistant use a tool.

## Recommended core
| Need | Choice | Why |
|---|---|---|
| Development assistant | Claude Code | In use, works in the terminal with Git |
| Code and tasks | GitHub | In use |
| Interface design | Figma, or Penpot if the free limits get in the way | Both have an official connection |
| Pictures, icons, print | Affinity | Free app for macOS and Windows |
| Web | TypeScript, React, Next.js, Tailwind CSS | One language for interface and server |
| Data and sign-in | Supabase (PostgreSQL) | Free start, standard database |
| Desktop | Tauri | Small programs, reuses the web interface |
| Mobile | Expo (React Native) | Reuses the same language |
| Browser tests | Playwright | Free, all large browsers |

Nothing is installed before a product needs it.

## MCP connections
| Tool | Connection | Note |
|---|---|---|
| GitHub | Official | The command line tool covers today's needs |
| Figma | [Official](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/) | Free plan: up to 20 reading calls a month |
| Penpot | [Official](https://help.penpot.app/mcp/) | Remote or on your own computer. One personal key |
| Supabase | [Official](https://supabase.com/docs/guides/getting-started/mcp) | Use read-only and one project |
| Expo | [Official](https://docs.expo.dev/eas/ai/mcp/) | Sign-in needed |
| Flutter and Dart | [Official](https://dart.dev/tools/mcp-server) | Not needed with Expo |
| Xcode | [Official](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode) | Runs on the Mac through `xcrun mcpbridge` |
| Slack | [Official](https://docs.slack.dev/ai/slack-mcp-server/) | Workspace administrators control it |
| Playwright | Official, by Microsoft | Reported by directories, maker's page not read in this check |
| Affinity, Tauri, Electron, .NET | Not checked | Treat any connection found as unofficial until proven |

## Before adding a tool
Official or clearly maintained, smallest access, a price we know, a way to remove it. Never two connections for the same service.
