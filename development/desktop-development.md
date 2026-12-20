# Desktop development

Status: **research.** Today's products are plugins and need no installer.

| Choice | Strength | Weakness |
|---|---|---|
| **Tauri (recommended)** | Small programs, web interface | Some parts in Rust |
| Electron | Mature, same browser engine everywhere | Large, uses more memory |
| SwiftUI | Natural on macOS | macOS only |
| .NET | Natural on Windows, we know it | Mac support depends on the framework |

## Signing
Unsigned programs show a warning on both systems.
- **macOS:** Apple Developer Program, then signing and notarisation.
- **Windows:** Microsoft's own [signing service](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart) accepts individuals only from the United States and Canada. Elsewhere an individual needs a certificate from another provider, or the Microsoft Store.

**Next:** a small Tauri and Electron test when a desktop product is chosen.
