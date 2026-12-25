# Beyond Space Trader (Asciiverse packaging)

Antonio Vázquez Araujo's terminal edition of Space Trader (Java, Lanterna,
GPL-3.0-or-later), packaged for the Asciiverse catalog (id and command
`beyond-space-trader`, kind `game`, genre `trading`). Not our code: keep our
changes small and separate, and list every one in PATCHES.md. `AGENTS.md` is
upstream's.

- `upstream` is github.com/antoniovazquezaraujo/beyond-space-trader (branch
  `develop`); ours is branch `asciiverse`, `origin`
  github.com/theasciiverse/beyond-space-trader. Never push upstream's tags.
- Build: `asciiverse/build.sh jar`, then `asciiverse/build.sh stage`; run
  `stage/beyond-space-trader`. Needs a JDK 21 or newer and Maven.
- Test: `mvn -Dexec.skip=true test` (half a minute), then
  `python3 asciiverse/check.py stage/beyond-space-trader` (needs pyte).
- Release: tag `v<upstream version>-av.<n>` and push it.
- Saves and settings: `$XDG_STATE_HOME/beyond-space-trader`. For scripted runs
  set HOME and XDG_STATE_HOME to a scratch folder in the same command, and pass
  `--mute`.
- Preview: `asciiverse/record-preview.sh stage`. Every galaxy is random: record
  a few and keep one with a pirate.
- Catalog drafts: `asciiverse/beyond-space-trader.toml` and `.md`, copied to hub.
- The recipe for Java titles is in LeTrain's PATCHES.md.
