#!/usr/bin/env python3
"""
Push specific theme assets to the live main theme (divyaprabhafoods).

Requires:
  export SHOPIFY_ACCESS_TOKEN=shpat_...

Optional:
  export SHOPIFY_SHOP_URL=https://divyaprabhafoods.myshopify.com
  export SHOPIFY_THEME_ID=161791869142
  export THEME_ASSETS=comma,separated,asset/keys

Default THEME_ASSETS: cart-drawer close fix files.
"""

from __future__ import annotations

import json
import os
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOP_URL = os.environ.get("SHOPIFY_SHOP_URL", "https://divyaprabhafoods.myshopify.com").rstrip("/")
TOKEN = os.environ.get("SHOPIFY_ACCESS_TOKEN", "").strip()
KNOWN_THEME_ID = int(os.environ.get("SHOPIFY_THEME_ID", "161791869142"))
API = "2024-04"
CTX = ssl.create_default_context()

DEFAULT_ASSETS = [
    "assets/jquery.interact-function.js.liquid",
    "sections/product-detail-section.liquid",
    "sections/custom-product-grid.liquid",
    "sections/custom-collection-with-filters.liquid",
]


def assets_from_env() -> list[str]:
    raw = os.environ.get("THEME_ASSETS", "").strip()
    if not raw:
        return DEFAULT_ASSETS
    return [a.strip() for a in raw.split(",") if a.strip()]


def request(method: str, path: str, payload: dict | None = None) -> dict:
    url = f"{SHOP_URL}/admin/api/{API}/{path.lstrip('/')}"
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "X-Shopify-Access-Token": TOKEN,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, context=CTX) as resp:
            body = resp.read().decode()
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", "ignore")
        raise RuntimeError(f"{method} {path} → HTTP {e.code}: {err[:500]}") from e


def resolve_theme_id() -> int:
    try:
        themes = request("GET", "themes.json").get("themes") or []
        for t in themes:
            if t.get("role") == "main":
                print(f"Main theme: {t.get('name')} ({t['id']})")
                return int(t["id"])
        print("No main theme via API; using KNOWN_THEME_ID", KNOWN_THEME_ID)
    except Exception as e:
        print("Theme list failed:", e, "— using KNOWN_THEME_ID", KNOWN_THEME_ID)
    return KNOWN_THEME_ID


def push_assets(theme_id: int, assets: list[str]) -> None:
    for rel in assets:
        path = ROOT / rel
        if not path.exists():
            raise SystemExit(f"Missing asset file: {path}")
        value = path.read_text(encoding="utf-8")
        payload = {"asset": {"key": rel, "value": value}}
        request("PUT", f"themes/{theme_id}/assets.json", payload)
        print(f"  ✓ pushed {rel}")


def main() -> None:
    if not TOKEN or TOKEN.startswith("os.environ"):
        raise SystemExit("Set SHOPIFY_ACCESS_TOKEN first")
    assets = assets_from_env()
    theme_id = resolve_theme_id()
    print(f"Pushing {len(assets)} asset(s) to theme {theme_id}…")
    push_assets(theme_id, assets)
    print("Live theme push complete.")


if __name__ == "__main__":
    main()
