#!/usr/bin/env python3
"""Read-only APK string/URL triage. Does not modify or rebuild the APK."""
from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

URL_RE = re.compile(rb"https?://[^\x00-\x20\"'<>]{4,500}", re.IGNORECASE)
TERM_RE = re.compile(
    rb"telegram|t\.me|join_url|update required|expire_date|"
    rb"fetchconfig|fetchdomain|modcontroller|authorization|license",
    re.IGNORECASE,
)
TEXT_EXTS = (".json", ".xml", ".txt", ".html", ".js", ".properties", ".ini", ".cfg")


def printable(data: bytes) -> str:
    return data.decode("utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.apk.is_file():
        parser.error(f"APK not found: {args.apk}")

    lines = [f"Read-only APK triage: {args.apk.name}", ""]
    try:
        with zipfile.ZipFile(args.apk) as archive:
            for info in archive.infolist():
                if info.is_dir() or info.file_size > 32 * 1024 * 1024:
                    continue
                name = info.filename
                if not (name.endswith(".dex") or name.lower().endswith(TEXT_EXTS)):
                    continue
                try:
                    data = archive.read(info)
                except (OSError, zipfile.BadZipFile):
                    continue

                urls = sorted({printable(m.group()).rstrip(".,);]") for m in URL_RE.finditer(data)})
                terms = sorted({printable(m.group()).lower() for m in TERM_RE.finditer(data)})
                if urls or terms:
                    lines.append(f"[{name}]")
                    if urls:
                        lines.append("URLs:")
                        lines.extend(f"  - {u}" for u in urls)
                    if terms:
                        lines.append("Matched indicators:")
                        lines.extend(f"  - {t}" for t in terms)
                    lines.append("")
    except zipfile.BadZipFile:
        parser.error("The input is not a readable APK/ZIP archive.")

    if len(lines) == 2:
        lines.append("No matching strings found. This does not prove the APK is safe.")
    report = "\n".join(lines) + "\n"
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    print(report, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
