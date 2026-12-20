# Testing

| Kind | When | Who |
|---|---|---|
| Logic | Before the code, on every push | Automatic |
| Interface | For the main paths | Playwright, when there is a web or desktop app |
| By hand | Before every release, with a written list | Owner |
| Outside testers | Before a stable version | People who agreed to it |

## Rules
- Write down the version, system and date of every test.
- "Passed" means seen, not expected.
- A fixed fault gets a test, so that it stays fixed.
- Test with copies, never with someone's only data.
- What was not tested is listed in the release notes.
