# accept_language.py - Accept-Language header parsing
#
# Copyright (C) 2021 The langtags-py authors
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
from __future__ import annotations


def parse_accept_language(header: str) -> list[tuple[str, float]]:
    """Return (language, quality) pairs ordered by descending quality."""
    items: list[tuple[str, float]] = []
    for part in header.split(","):
        part = part.strip()
        if not part:
            continue
        lang, _, params = part.partition(";")
        quality = 1.0
        params = params.strip()
        if params.startswith("q="):
            try:
                quality = float(params[2:])
            except ValueError:
                continue
        items.append((lang.strip().lower(), quality))
    return sorted(items, key=lambda item: item[1], reverse=True)
