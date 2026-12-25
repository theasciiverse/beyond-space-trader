# Changes from upstream

This is the Asciiverse packaging of
[Beyond Space Trader](https://github.com/antoniovazquezaraujo/beyond-space-trader)
by Antonio Vázquez Araujo, a terminal edition of Pieter Spronck's Space Trader
(Java, Lanterna, GNU General Public License 3.0 or later, `LICENSE`; the games
it grew out of are in `NOTICE`). Upstream is the `upstream` remote; this build
is v0.2.0 and the two changes after it on its `develop` branch (df56e0e: new
screenshots, and the hull and shield labels in the player's language).

## Code

- **Always in the terminal** (`LanternaApp.java`): Lanterna could open a Swing
  window; it is told to use the text terminal.
- **Windows** (`LauncherTerminal.java`, new, with a test; `LanternaApp.java`;
  `asciiverse/beyond-space-trader.c`, new): Lanterna has no Windows console
  support, and Java cannot set the console up. `beyond-space-trader.exe` does
  it: VT mode, keys to the game through a pipe, window sizes the same way, and
  the console restored at the end. The same as in our LeTrain.
- **Ship art** (`ShipArtFile.java`): also found in the folder that
  `-Dbst.ships` names, because the game no longer runs in its own folder.
- **Session log** (`LanternaApp.java`): nothing by default, because it went to
  the screen of the game; `LOG_LEVEL=info beyond-space-trader 2>bst.log`
  writes one.

## Packaging

- **State folder**: the game keeps `save/`, `data/`, `custom/` and
  `settings.properties` in the current folder, so the launchers start it in
  `$XDG_STATE_HOME/beyond-space-trader` (default
  `~/.local/state/beyond-space-trader`; Windows
  `%LOCALAPPDATA%\beyond-space-trader`). Ship art in a `ships/` folder there
  wins over ours.
- **The window size** (`asciiverse/build.sh`): the Java runtime has one module
  more than upstream's, `jdk.unsupported`. Without it Lanterna never hears that
  the window has a new size.
- Upstream's workflows are removed on this branch: its release workflow starts
  on tags like ours and publishes elsewhere. Its Dependabot settings too:
  library updates come with upstream's versions.
- `asciiverse/build.sh` (new): one jar for every platform, and per platform a
  folder with the launcher, the jar, the ship art and a small Java runtime.
- `asciiverse/beyond-space-trader.sh` (new): the launcher.
- **A package without Java**, `beyond-space-trader-java.tar.gz`
  (`asciiverse/build.sh small`, `asciiverse/beyond-space-trader-java.sh`, new):
  for Linux and macOS with a Java 17 or newer, less than a third of the size.
- `asciiverse/THIRD-PARTY.md` (new): what else is inside; in the archives, with
  the sound credits from `docs/developer/sounds.md`.
- `.github/workflows/asciiverse-release.yml` (new): runs upstream's tests,
  builds the jar once and the archives for Linux (glibc), macOS and Windows,
  x86-64 and ARM64, plays each of them for a short while, and adds SHA256SUMS,
  on a `*-av.*` tag. Java comes from Amazon Corretto 25, and for Windows from
  Microsoft's build.
- `.github/workflows/asciiverse-smoke.yml`, `asciiverse/smoke-local.py` (new):
  hub's smoke test against this repo's own release.
- `.github/workflows/asciiverse-java.yml` (new): tests the package without Java.
- `asciiverse/check.py`, `asciiverse/play.py` (new): plays the game for a short
  while in a pseudo-terminal (a new commander, a purchase, a new window size,
  saving, quitting, loading).
- `asciiverse/record-preview.sh`, `asciiverse/drive.py` (new): the preview.
- `asciiverse/beyond-space-trader.toml`, `.md`, `.cast` (new): the catalog
  manifest, store page and preview.
- `CLAUDE.md`, `PATCHES.md`, `UPSTREAM.md` (new): notes.
