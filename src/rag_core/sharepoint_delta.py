"""Portfolio-safe Microsoft Graph delta-sync concept.

This module intentionally contains no tenant, site, drive, URL, or credential
values. It models the state transition used by delta-style document sync.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class DeltaItem:
    item_id: str
    name: str
    changed: bool = True
    deleted: bool = False


@dataclass(frozen=True)
class DeltaPage:
    items: list[DeltaItem]
    next_token: str | None


def apply_delta_page(existing_ids: set[str], page: DeltaPage) -> set[str]:
    updated = set(existing_ids)
    for item in page.items:
        if item.deleted:
            updated.discard(item.item_id)
        elif item.changed:
            updated.add(item.item_id)
    return updated


def replay_pages(pages: Iterable[DeltaPage]) -> set[str]:
    current: set[str] = set()
    for page in pages:
        current = apply_delta_page(current, page)
    return current

