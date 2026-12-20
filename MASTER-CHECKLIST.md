# Master checklist

Last checked: 20 December 2026.

| Mark | Meaning |
|---|---|
| `[x]` | Completed, with evidence |
| `[~]` | In progress |
| `[ ]` | Not started |
| `[!]` | Blocked |
| `[?]` | Needs verification |

An item is completed only when someone can check it. A plan or a conversation is not evidence. Security details and costs are kept privately.

## Studio setup
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[x]` | Identity rules for developer, products and studio | [STUDIO_IDENTITY_ARCHITECTURE.md](STUDIO_IDENTITY_ARCHITECTURE.md) | Follow them in every new document | High |
| `[~]` | Logo and visual rules | An emblem exists | Final files after the studio's name is decided | High |
| `[!]` | Parent studio name | Undecided, owner's decision | Check trade marks, companies, domains and commercial use first | High |
| `[ ]` | Domain | None | Choose after the name is decided | High |
| `[ ]` | Website | None | One page: who, what, where | Medium |
| `[ ]` | Studio email | None | After the domain | Medium |

## Development infrastructure
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[x]` | Public headquarters repository | This repository | Review every month | High |
| `[x]` | Second Opinion: public page and release | [v0.7.35](https://github.com/sec0nd0pini0n/second-opinion/releases) | Add topics and protect `main` | Medium |
| `[x]` | The Football Executive: documents, checks, board | [Repository](https://github.com/sec0nd0pini0n/the-football-executive) | Review open pull requests | High |
| `[x]` | Automatic checks for public files | [Workflow](.github/workflows/checks.yml) | Keep it fast | Medium |
| `[~]` | Design system shared by all products | Exists for one product | [development/design-system.md](development/design-system.md) | Medium |
| `[ ]` | Signed installers for desktop software | None | Needed only for the first own desktop app | Low |
| `[ ]` | App store accounts | None | Open when a mobile product is approved | Low |

## Product launch
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[x]` | Launch checklist | [Template](templates/launch-checklist.md) | Use it for the next release | Medium |
| `[~]` | Update notifications | Second Opinion publishes its latest version number | One format for all products | Medium |
| `[x]` | Feedback and bugs | Issue forms here and for both products | Look at the first reports | Medium |
| `[ ]` | One support route | None | Decide after email and community | Medium |

## Marketing and community
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[~]` | Community server | Built, closed to the public | Owner decides when to open | Medium |
| `[?]` | Support page on Ko-fi | [Linked](https://ko-fi.com/sec0nd0pini0n) from the product page. The site refuses automatic checks | Owner confirms that texts are up to date | Low |
| `[?]` | Pages on download and community sites | Not checked in this audit | List only pages confirmed by the owner | Medium |
| `[ ]` | YouTube, Reddit and other channels | None confirmed | Start one channel, not five | Low |
| `[ ]` | Website analytics | None | After the website | Low |

## Security
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[x]` | Private way to report a problem | [SECURITY.md](SECURITY.md), and both product pages | Keep in every new repository | High |
| `[x]` | Secrets and personal data stopped before publishing | [tools/check-public.sh](tools/check-public.sh) | Add to every public repository | High |
| `[~]` | Accounts, backups, recovery | Kept privately | Reviewed privately | High |

## Legal
| Status | Item | Evidence | Next action | Priority |
|---|---|---|---|---|
| `[~]` | Copyright notice for this repository | [LICENSE](LICENSE) names the working title | Owner decides on the correction | Medium |
| `[!]` | Licence for each product | Owner's decision | [business/legal-and-licensing.md](business/legal-and-licensing.md) | Medium |
| `[ ]` | Privacy notice and terms for the website | None | Before the website collects anything | Medium |
