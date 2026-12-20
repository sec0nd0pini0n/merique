# Hosting

Status: **nothing is hosted today.** Both products run on the user's own computer.

| Need | Recommendation | When |
|---|---|---|
| Website | Static files on Cloudflare Pages | With the domain |
| Product downloads | GitHub Releases | In use |
| Version check | One small public file per product | In use for Second Opinion |
| Database and sign-in | Supabase | Only when a product needs accounts |
| Background work | A worker at the same provider as the website | Only when needed |

Rules: no server without a product that needs it, a spending limit on every paid service, data in the EU for European users where possible, and a written way to leave each provider.
