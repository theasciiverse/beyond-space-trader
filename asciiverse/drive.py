#!/usr/bin/env python3
"""Plays Beyond Space Trader in a tmux pane, for the catalog preview.

  python3 -I asciiverse/drive.py SOCKET SESSION

A new commander buys the hold full, picks a system in range and flies; on the
way it ignores traders and the police, and shoots at pirates. Every galaxy is
another one, so record a few and keep the best. Says on stderr what it met.
"""
import re
import subprocess
import sys
import time

SOCKET, SESSION = sys.argv[1:3]
START = time.time()

def tmux(*args):
    return subprocess.run(["tmux", "-L", SOCKET, *args], capture_output=True, text=True).stdout

def screen():
    return tmux("capture-pane", "-p", "-t", SESSION)

def key(name, pause=0.4):
    tmux("send-keys", "-t", SESSION, name)
    time.sleep(pause)

def pick_target():
    """The first system in range, looking around from the current one."""
    for way in ("Right", "Down", "Left", "Up", "Right", "Down", "Left", "Up"):
        key(way, 0.8)
        seen = screen()
        far = re.search(r"(\d+) parsecs", seen)
        if far and "out of range" not in seen and 0 < int(far[1]) <= 14:
            return True
    return False

def meeting():
    """Answers one encounter; false when there is none."""
    seen = screen()
    if not re.search(r"\[[A-Z]\] (Attack|Ignore|Surrender|Submit|Flee|Plunder|Board|Drink|Meet)", seen):
        return False
    kind = re.search(r"you encounter an? (\w+ \w+)", seen)
    print(f"{time.time() - START:.0f} s: {kind[1] if kind else '?'}", file=sys.stderr)
    time.sleep(2.2)
    for _ in range(24):
        seen = screen()
        if "[P] Plunder" in seen:
            key("p", 2)
            key("Escape", 1)
        elif "[I] Ignore" in seen:
            key("i", 1)
        elif "[U] Submit" in seen:
            key("u", 2)
            key("Enter", 1)
        elif "[A] Attack" in seen:
            key("Space", 0.9)
        elif "Day 0" in seen or "[TAB] map" in seen:
            return True
        else:
            key("Enter", 1)
    return True

def main():
    time.sleep(2.5)
    key("a", 1)
    key("F2", 0.8)
    key("Enter", 0.8)
    key("Down", 0.3)               # Easy
    key("Enter", 0.6)
    for points in "4921":
        key(points, 0.25)
        key("Enter", 0.35)
    time.sleep(1.5)
    key("c", 1.5)
    key("B", 1)
    key("Escape", 1)
    for _ in range(4):
        if time.time() - START > 38 or not pick_target():
            break
        time.sleep(1.2)
        key("Space", 1.5)
        for _ in range(4):
            if not meeting():
                break
        time.sleep(1.2)
        key("c", 1.6)
        key("S", 1)
        key("B", 1.4)
        key("Escape", 0.8)
        key("v", 0.8)
        key("f", 0.6)
        key("Enter", 0.6)
        key("Escape", 0.8)
    time.sleep(1.5)


main()
