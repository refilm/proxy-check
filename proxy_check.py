"""Find missing proxies. Run: python3 proxy_check.py ORIGINALS PROXIES
Use separate folders with matching subfolders. A.mov matches A.mp4 or A_proxy.mov.
Checks names only. No files are changed.
"""
import argparse
from pathlib import Path

def clips(folder):
    for path in folder.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".mov", ".mp4", ".mxf", ".braw", ".r3d", ".mkv"}:
            yield path.relative_to(folder)

def key(path):
    return (path.parent / path.stem).as_posix().casefold()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("originals", type=Path)
    parser.add_argument("proxies", type=Path)
    args = parser.parse_args()
    a, b = args.originals.resolve(), args.proxies.resolve()
    if not a.is_dir() or not b.is_dir() or a == b or a in b.parents or b in a.parents:
        parser.error("Choose two separate, non-nested folders.")
    proxies = {key(p) for p in clips(b)}
    originals = sorted(clips(a))
    missing = [p for p in originals if key(p) not in proxies and key(p) + "_proxy" not in proxies]
    for p in missing:
        print(p)
    print(f"Missing proxies: {len(missing)} of {len(originals)} clips")
