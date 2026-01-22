# -*- coding: utf-8 -*-
"""
Install skills from this repo into a local skills directory.

Targets:
  - codex:  ~/.codex/skills/<skill>/SKILL.md
  - claude: ~/.claude/skills/<skill>/skill.md

Usage:
  python scripts/install.py --target codex
  python scripts/install.py --target claude

Optional:
  --codex-home PATH   (defaults to $CODEX_HOME or ~/.codex)
  --claude-home PATH  (defaults to ~/.claude)
  --no-backup         (do not create .bak-<timestamp>)
"""

from __future__ import annotations

import argparse
import shutil
from datetime import datetime
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def iter_skills() -> list[tuple[str, Path]]:
    skills_dir = repo_root() / "skills"
    out: list[tuple[str, Path]] = []
    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        src = skill_dir / "skill.md"
        if src.exists():
            out.append((skill_dir.name, src))
    return out


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def backup_file(path: Path, stamp: str) -> None:
    bak = path.with_name(path.name + f".bak-{stamp}")
    shutil.copy2(path, bak)


def install_codex(codex_home: Path, do_backup: bool) -> int:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    copied = 0
    for name, src in iter_skills():
        dst = codex_home / "skills" / name / "SKILL.md"
        ensure_parent(dst)
        if do_backup and dst.exists():
            backup_file(dst, stamp)
        shutil.copy2(src, dst)
        copied += 1
        print(f"[codex] {name}: {src} -> {dst}")
    return copied


def install_claude(claude_home: Path, do_backup: bool) -> int:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    copied = 0
    for name, src in iter_skills():
        dst = claude_home / "skills" / name / "skill.md"
        ensure_parent(dst)
        if do_backup and dst.exists():
            backup_file(dst, stamp)
        shutil.copy2(src, dst)
        copied += 1
        print(f"[claude] {name}: {src} -> {dst}")
    return copied


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", choices=["codex", "claude"], required=True)
    parser.add_argument("--codex-home", type=Path, default=None)
    parser.add_argument("--claude-home", type=Path, default=None)
    parser.add_argument("--no-backup", action="store_true")
    args = parser.parse_args()

    do_backup = not args.no_backup

    if args.target == "codex":
        codex_home = args.codex_home or Path(
            Path.home() / ".codex"
        )
        # Respect CODEX_HOME if set
        env = __import__("os").environ.get("CODEX_HOME")
        if args.codex_home is None and env:
            codex_home = Path(env)
        count = install_codex(codex_home, do_backup)
        print(f"Installed {count} skill(s) to {codex_home / 'skills'}")
        return 0

    claude_home = args.claude_home or (Path.home() / ".claude")
    count = install_claude(claude_home, do_backup)
    print(f"Installed {count} skill(s) to {claude_home / 'skills'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

