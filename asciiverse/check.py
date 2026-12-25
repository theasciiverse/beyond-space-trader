"""Plays a short while of Beyond Space Trader: a new commander, buying water, a
new window size, saving, quitting, loading.

    python3 check.py PATH/TO/beyond-space-trader [ANOTHER/beyond-space-trader]

With two, the second loads what the first saved. Everything goes to a scratch
folder. Needs what play.py needs.
"""
import os
import pathlib
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from play import WINDOWS, Play

F2, F5, F9 = "\x1bOQ", "\x1b[15~", "\x1b[20~"
home = tempfile.mkdtemp()
env = {"HOME": home, "LOCALAPPDATA": home, "XDG_STATE_HOME": "" if WINDOWS else home}
save = pathlib.Path(home) / "beyond-space-trader" / "save" / "first.sav"


def start(program):
    begin = time.time()
    game = Play([os.path.abspath(program), "--mute"], env=env)
    game.wait(r"Space Trader|___/___/", 60)
    print(f"ok: title after {time.time() - begin:.1f} s")
    game.send("a")                 # any key
    game.wait(r"New game \(F2\)")
    return game


g = start(sys.argv[1])
g.send(F2)
g.wait(r"Your name")
g.send("\r")
g.wait(r"Choose the difficulty")
g.send("\r")
for skill in ("Pilot", "Fighter", "Trader", "Engineer"):
    g.wait(f"Extra points for {skill}")
    g.send("4")
    g.send("\r")
g.wait(r"Day 0 · 1,000 cr")
g.send("c")
g.wait(r"> Water")
g.send("B")                        # as much as fits
g.wait(r"Cargo [1-9]\d*/")
if "1,000 cr. · Debt" in g.text():
    g.fail("the water was free")
money = g.wait(r"Day 0 · (\d+) cr")[1]
g.resize(120, 36)
if not any(len(line) > 110 for line in g.text().splitlines()):
    g.fail("the new size is not in use")
print("ok: size")
g.send("\x1b", 1)                  # Escape alone: closes the panel
g.send(F5)
g.wait(r"Choose the file name")
for _ in range(4):                 # past the lists of files and folders
    g.send("\t")
    g.send("first")
    if "first" in g.text():
        break
g.send("\t")
g.send("\r", 1.5)
if not save.is_file():
    g.fail(f"no {save}")
print("ok: saved")
g.send("\x1b", 1)
g.send("\r", 1)
if code := g.exit(15):
    g.fail(f"exit code {code}")
print("ok: quit", flush=True)

g = start(sys.argv[-1])
g.send(F9)
g.wait(r"first\.sav")
g.send("\r")
g.send("\r", 1.5)
g.wait(rf"Day 0 · {money} cr")
print("ok: loaded", flush=True)
g.stop()
os._exit(0)
