#!/usr/bin/env python
from __future__ import annotations

import argparse
import os
import subprocess
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("version", help="Tabler Icons dotted version")
    args = parser.parse_args(argv)

    process = subprocess.run(
        [
            "curl",
            "--fail",
            "--location",
            f"https://github.com/tabler/tabler-icons/archive/refs/tags/v{args.version}.zip",
        ],
        stdout=subprocess.PIPE,
    )
    if process.returncode != 0:
        raise SystemExit(1)

    input_zip = ZipFile(BytesIO(process.stdout))
    output_path = "src/django_tabler_icons/tabler_icons.zip"
    try:
        os.remove(output_path)
    except FileNotFoundError:
        pass

    count = 0
    with ZipFile(output_path, "w", compression=ZIP_DEFLATED, compresslevel=9) as output_zip:
        for name in sorted(input_zip.namelist()):
            marker = "/icons/"
            if marker not in name or not name.endswith(".svg"):
                continue
            suffix = name.split(marker, 1)[1]
            parts = suffix.split("/", 1)
            if len(parts) != 2 or parts[0] not in {"outline", "filled"}:
                continue
            output_zip.writestr(
                suffix,
                input_zip.read(name),
            )
            count += 1

    print(f"Wrote {count} icons to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

