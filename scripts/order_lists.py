#!/usr/bin/env python3
"""Put RU configs first in all_configs.txt (no duplicates, header comments kept).

Runs right after fetch_vpn.py. Format of the file does not change: same
comment header, one config per line.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def split(path):
    head, body = [], []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        (body if body or (line.strip() and not line.startswith("#")) else head).append(line)
    return head, [l.strip() for l in body if l.strip() and not l.startswith("#")]


def main():
    all_path, ru_path = ROOT / "all_configs.txt", ROOT / "ru_configs.txt"
    if not all_path.exists() or not ru_path.exists():
        return
    head, all_cfg = split(all_path)
    _, ru_cfg = split(ru_path)
    seen, ordered = set(), []
    for line in ru_cfg + all_cfg:
        if line not in seen:
            seen.add(line)
            ordered.append(line)
    all_path.write_text("\n".join(head + ordered) + "\n", encoding="utf-8")
    print(f"[ORDER] all_configs.txt: {len(ru_cfg)} RU first, {len(ordered)} total")


if __name__ == "__main__":
    main()
