# Development stack

## In use
| Product | Technology |
|---|---|
| Second Opinion, The Football Executive | C# and .NET, as plugins for a Unity game |
| Automatic tests | xUnit |
| Checks on GitHub | GitHub Actions |

## Default for new products
TypeScript with React and Next.js for web, Tauri for desktop, Expo for mobile, PostgreSQL through Supabase for data. One language across all three keeps a small studio fast.

Leave the default when the product asks for it:

| Situation | Use |
|---|---|
| macOS only, deep system features | SwiftUI |
| Windows only, or existing C# logic | .NET |
| Heavy work in the background, on both systems | Electron or Tauri after a small test of both |
| Static page without an app | Plain HTML or Astro |

A change of the default is written down with the reason.
