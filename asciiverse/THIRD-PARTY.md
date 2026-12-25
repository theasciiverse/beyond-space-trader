# What is inside

Beyond Space Trader is under the GNU General Public License, version 3 or later
(`LICENSE`); `NOTICE` names the games it grew out of. Its source, with our
changes (`PATCHES.md`), is at https://github.com/theasciiverse/beyond-space-trader.
`lib/beyond-space-trader.jar` also holds this library, unchanged:

| Library | License | Source |
|---|---|---|
| Lanterna 3.1.5 | LGPL-3.0 | https://github.com/mabe02/lanterna |

Each class sits in the jar as an ordinary file, so the library can be replaced
by another version. The sounds are credited in `SOUND-CREDITS.md`.

`lib/runtime` is a small Java runtime made with `jlink` from an OpenJDK 25
build (GPL-2.0 with the Classpath Exception; the texts are in
`lib/runtime/legal`): Amazon Corretto on Linux and macOS, source at
https://github.com/corretto/corretto-25, and the Microsoft Build of OpenJDK on
Windows, source at https://github.com/microsoft/openjdk-jdk25u.
