#!/usr/bin/env python3
"""Assemble the GitHub Pages artifact in _site/ from site/ + generated data.

Data comes from the same commit as status.json, so README, badges and site
always describe one dataset_version.
"""

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "site"
OUT = ROOT / "_site"


def read_configs(name):
    path = ROOT / name
    if not path.exists():
        return []
    seen, out = set(), []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if line and not line.startswith("#") and "://" in line and line not in seen:
            seen.add(line)
            out.append(line)
    return out


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns("configs.json"))
    (OUT / ".nojekyll").touch()

    status = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
    shutil.copy(ROOT / "status.json", OUT / "status.json")
    assets = ROOT / "assets"
    if assets.exists():
        shutil.copytree(assets, OUT / "assets", dirs_exist_ok=True)

    data = {
        "updated": status["last_successful_check_at"],
        "dataset_version": status["dataset_version"],
        "verified": read_configs("verified_configs.txt"),
        "all": read_configs("all_configs.txt"),
    }
    (OUT / "configs.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    for p in sorted(OUT.rglob("*")):
        if p.is_file():
            print(f"{p.relative_to(OUT)}\t{p.stat().st_size}")


if __name__ == "__main__":
    main()
