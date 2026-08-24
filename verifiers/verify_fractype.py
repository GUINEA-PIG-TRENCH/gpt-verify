#!/usr/bin/env python3
"""Verify FracType 8-variant schema render + typing machine. Ported from Kaggle kernel v5 (2026-08-24)."""
import argparse, sys
from dataclasses import dataclass
from enum import Enum

class VinculumRole(Enum):
    GROUPING="grouping"; DIVISION="division"; MULTIPLICATION="multiplication"
    REPETITION="repetition"; RADICAL="radical"; CONJUGATE="conjugate"
    COMPLEMENT="complement"; NEGATION="negation"

GLYPH = {VinculumRole.GROUPING:"\u203e", VinculumRole.DIVISION:"\u2500",
         VinculumRole.MULTIPLICATION:"\u2550", VinculumRole.REPETITION:"\u2504",
         VinculumRole.RADICAL:"\u2500", VinculumRole.CONJUGATE:"\u203e",
         VinculumRole.COMPLEMENT:"\u1d9c", VinculumRole.NEGATION:"\u0336"}

@dataclass
class FracNode:
    top: object; bottom: object; role: VinculumRole = VinculumRole.DIVISION
    def to_terminal_lines(self):
        t = self.top.to_terminal_lines() if isinstance(self.top, FracNode) else [str(self.top)]
        b = self.bottom.to_terminal_lines() if isinstance(self.bottom, FracNode) else [str(self.bottom)]
        w = max(max(len(x) for x in t), max(len(x) for x in b))
        bar = GLYPH[self.role] * (w + 2)
        pad = lambda L: [" " + x.center(w) + " " for x in L]
        return pad(t) + [bar] + pad(b)

CONTRACTIONS={"im":"I'm","dont":"don't","cant":"can't","wont":"won't","isnt":"isn't"}
SNIPPETS={"/addr":"123 Forge St"}
PAIRS={"(":")","[":"]","{":"}"}

def word_rules(word):
    if word in SNIPPETS: return SNIPPETS[word], VinculumRole.REPETITION
    if word.isdigit() and len(word)>=5: return f"{int(word):,}", VinculumRole.GROUPING
    if word.lower() in CONTRACTIONS: return CONTRACTIONS[word.lower()], VinculumRole.NEGATION
    return word, None

@dataclass
class TypeSession:
    buffer:str=""; ghosts:list=None; log:list=None
    def __post_init__(self):
        if self.ghosts is None: self.ghosts=[]
        if self.log is None: self.log=[]
    def feed(self, ch):
        if ch in PAIRS: self.ghosts.append(ch); return ""
        if self.ghosts and ch == PAIRS[self.ghosts[-1]]: self.ghosts.pop(); return ""
        if ch==" " and self.buffer:
            out, role = word_rules(self.buffer)
            self.log.append({"w":self.buffer,"out":out,"role":role.value if role else None})
            self.buffer=""; return out+" "
        if ch not in " \n": self.buffer += ch
        return ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--typing-only", action="store_true")
    a = ap.parse_args()
    # schema variants
    passed = 0
    cases = [(r, "x", "y") for r in VinculumRole]
    for role, top, bot in cases:
        n = FracNode(top=top, bottom=bot, role=role)
        lines = n.to_terminal_lines()
        bar = lines[len(lines)//2]
        if GLYPH[role] in bar: passed += 1
        else: print(f"FAIL {role.value}")
    total = len(cases)
    print(f"schema variants: {passed}/{total}")
    if not a.typing_only or True:
        s = TypeSession()
        stream = "im typing ( nested [ pairs ] ok ) and 123456 plus /addr done"
        out = "".join(s.feed(c) for c in stream)
        ghosts_ok = len(s.ghosts)==0
        roles = {e["role"] for e in s.log if e["role"]}
        print(f"typing machine: ghosts_pending={len(s.ghosts)} roles={sorted(roles)} ratio={sum(len(e['out'].replace(' ','')) for e in s.log)/max(len(stream.replace(' ','')),1):.4f}")
    ok = passed==total and ghosts_ok and {"negation","grouping","repetition"} <= roles
    print("VERDICT:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__=="__main__":
    main()
