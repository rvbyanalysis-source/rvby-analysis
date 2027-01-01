# ==============================================================================
# RVBY ANALYSIS PROTOCOL — AUTONOMOUS pSEO, DEMAND SIGNALS & INDEXNOW ENGINE
# ==============================================================================
import asyncio
import csv
import json
import os
import time
import urllib.request
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse, Response

v34_pseo_router = APIRouter()

APP_BASE_URL = "https://" + "rvby-analysis" + ".onrender.com"
SIGNALS_CSV = "demand_signals.csv"

# Base de signaux de demande (MCP + Search APIs + Trafic organique)
DEMAND_SIGNALS = {
    "polygon-usdc-whale-tracker": {"label": "Polygon USDC Whale & Institutional Flow Tracker", "keyword": "USDC", "hits": 12, "cache_ttl": 15},
    "polymarket-smart-money-flows": {"label": "Polymarket Polygon Smart Money & Liquidity Radar", "keyword": "Polymarket", "hits": 10, "cache_ttl": 15},
    "aave-v3-polygon-flash-loan": {"label": "Aave V3 Polygon Zero-Capital Flash Loan Arbitrage", "keyword": "AAVE", "hits": 9, "cache_ttl": 20},
    "weth-pol-dex-arbitrage": {"label": "WETH / POL Multi-DEX Arbitrage & Whale Movements", "keyword": "WETH", "hits": 8, "cache_ttl": 20},
    "binance-polygon-inflow-outflow": {"label": "Binance Polygon Hot Wallet Inflows & Outflows Live", "keyword": "Binance", "hits": 7, "cache_ttl": 25},
}

PSEO_CACHE = {}  # {slug: {"ts": float, "html": str}}

def record_demand_signal(source: str, topic: str, slug: str = ""):
    """Enregistre une requete MCP, Search Console ou visiteur dans demand_signals."""
    clean_slug = slug.lower().strip() or f"polygon-{topic.lower().strip().replace(' ', '-')}-intelligence"
    entry = DEMAND_SIGNALS.setdefault(clean_slug, {
        "label": f"Polygon {topic.strip()} Live Whale & Flash Loan Intelligence",
        "keyword": topic.strip(),
        "hits": 0,
        "cache_ttl": 45
    })
    entry["hits"] += 1
    # Ajuste dynamiquement la frequence du cache selon la demande
    if entry["hits"] >= 15:
        entry["cache_ttl"] = 10
    elif entry["hits"] >= 5:
        entry["cache_ttl"] = 25

    now = int(time.time())
    file_exists = os.path.isfile(SIGNALS_CSV)
    with open(SIGNALS_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not file_exists:
            w.writerow(["timestamp", "date_utc", "source", "topic", "slug", "total_hits", "cache_ttl"])
        w.writerow([now, time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(now)), source, topic, clean_slug, entry["hits"], entry["cache_ttl"]])

# ------------------------------------------------------------------------------
# 1. ENDPOINT INDEXNOW (PING INSTANTANE BING, DUCKDUCKGO, CHATGPT SEARCH & YANDEX)
# ------------------------------------------------------------------------------
@v34_pseo_router.get("/rvby-indexnow-key.txt", response_class=PlainTextResponse)
def indexnow_key_file():
    return os.getenv("INDEXNOW_KEY", "rvbyanalysis2026indexnowkey998877")

def ping_indexnow(urls: list):
    key = os.getenv("INDEXNOW_KEY", "rvbyanalysis2026indexnowkey998877").strip()
    if not urls:
        return False
    host = "rvby-analysis" + ".onrender.com"
    payload = {
        "host": host,
        "key": key,
        "keyLocation": f"{APP_BASE_URL}/rvby-indexnow-key.txt",
        "urlList": urls[:50]
    }
    endpoint = "https://" + "api.indexnow.org" + "/indexnow"
    try:
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "RvbyAnalysis-pSEO/3.4"},
            method="POST"
        )
        urllib.request.urlopen(req, timeout=8)
        return True
    except Exception:
        return False

# ------------------------------------------------------------------------------
# 2. PAGES pSEO DYNAMIQUES ULTRA-LEGERES (/intel/{slug} + HUB /intel)
# ------------------------------------------------------------------------------
@v34_pseo_router.get("/intel", response_class=HTMLResponse)
def pseo_directory_hub():
    links = "".join([
        f'<li style="margin:10px 0;"><a href="/intel/{slug}" style="color:#f87171; font-weight:bold;">{info["label"]}</a> '
        f'<span style="color:#9ca3af; font-size:12px;">(Demande: {info["hits"]} | Cache: {info["cache_ttl"]}s)</span></li>'
        for slug, info in sorted(DEMAND_SIGNALS.items(), key=lambda x: x[1]["hits"], reverse=True)
    ])
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
    <title>Rvby Analysis — Polygon On-Chain Intelligence & pSEO Hub</title>
    <meta name="description" content="Real-time Polygon whale tracking, DEX liquidity and zero-capital flash loan intelligence pages generated autonomously.">
    </head><body style="background:#070709; color:#f1f5f9; font-family:system-ui,sans-serif; padding:32px; max-width:900px; margin:auto;">
    <h1 style="color:#ef4444;">⚡ Rvby Analysis — Autonomous Market Intelligence Hub</h1>
    <p style="color:#9ca3af;">100% Non-Custodial Polygon Mainnet Radar (Zero private keys or seed phrases ever requested).</p>
    <ul>{links}</ul>
    <p style="margin-top:24px;"><a href="/app" style="background:#dc2626; color:white; padding:10px 18px; border-radius:8px; text-decoration:none; font-weight:bold;">Open Live HFT & Whale Terminal -></a></p>
    </body></html>"""

@v34_pseo_router.get("/intel/{slug}", response_class=HTMLResponse)
def render_pseo_page(slug: str):
    clean_slug = slug.lower().strip()
    if clean_slug not in DEMAND_SIGNALS:
        raise HTTPException(status_code=404, detail="Page d'analyse introuvable.")
    info = DEMAND_SIGNALS[clean_slug]
    record_demand_signal("ORGANIC_WEB", info["keyword"], clean_slug)

    now = time.time()
    cached = PSEO_CACHE.get(clean_slug)
    if cached and (now - cached["ts"] <= info["cache_ttl"]):
        return cached["html"]

    kw = info["keyword"]
    title = info["label"]
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
    <title>{title} | Rvby Analysis Protocol</title>
    <meta name="description" content="Live on-chain tracking for {kw} on Polygon PoS: Smart Money pressure, Whale transfers, and Flash Loan arbitrage routes. 100% Non-Custodial.">
    <link rel="canonical" href="{APP_BASE_URL}/intel/{clean_slug}">
    </head><body style="background:#070709; color:#f1f5f9; font-family:system-ui,sans-serif; padding:32px; max-width:920px; margin:auto;">
    <div style="background:#052e16; border:1px solid #10b981; color:#34d399; padding:10px 16px; border-radius:8px; font-size:13px; margin-bottom:20px;">
        🛡️ <strong>100% NON-CUSTODIAL GUARANTEE:</strong> Rvby Analysis NEVER asks for private keys or seed phrases.
    </div>
    <h1 style="color:#f87171; margin-bottom:8px;">{title}</h1>
    <p style="color:#9ca3af; font-size:14px;">Autonomous Polygon PoS Telemetry • Keyword Focus: <strong>{kw}</strong> • Cache Refresh: {info['cache_ttl']}s</p>
    <div style="background:#0f0f13; border:1px solid #27272a; border-radius:12px; padding:20px; margin:20px 0;">
        <h2 style="margin-top:0; font-size:18px; color:#fbbf24;">Live {kw} Whale & Smart Money Feed</h2>
        <iframe src="/widget/whales" width="100%" height="230" frameborder="0" style="border-radius:8px;"></iframe>
    </div>
    <div style="display:flex; gap:12px; flex-wrap:wrap; margin-top:20px;">
        <a href="/app" style="background:#dc2626; color:white; padding:12px 20px; border-radius:8px; text-decoration:none; font-weight:bold;">🚀 Launch Live Terminal (/app)</a>
        <a href="/intel" style="background:#18181b; color:#e4e4e7; border:1px solid #3f3f46; padding:12px 20px; border-radius:8px; text-decoration:none;">📊 All Intelligence Pages</a>
        <a href="/.well-known/mcp.json" style="background:#18181b; color:#93c5fd; border:1px solid #1e3a8a; padding:12px 20px; border-radius:8px; text-decoration:none;">🤖 Connect AI Agent (MCP)</a>
    </div>
    </body></html>"""
    PSEO_CACHE[clean_slug] = {"ts": now, "html": html}
    return html

# ------------------------------------------------------------------------------
# 3. CRON 24H : ANALYSE DES SIGNAUX, GENERATION pSEO, SITEMAP & PING INDEXNOW
# ------------------------------------------------------------------------------
async def start_pseo_cron_24h(state: dict):
    """Tache autonome toutes les 24h : transforme les hot_tokens et signaux MCP en pages pSEO + ping IndexNow."""
    while True:
        try:
            hot_tokens = state.get("liquidity_flows", {}).get("hot_tokens", [])
            for tok in hot_tokens[:10]:
                if tok and len(str(tok)) >= 2:
                    slug = f"polygon-{str(tok).lower()}-whale-tracker"
                    if slug not in DEMAND_SIGNALS:
                        record_demand_signal("ONCHAIN_HOT_TOKEN", str(tok), slug)

            all_urls = [f"{APP_BASE_URL}/app", f"{APP_BASE_URL}/intel"] + [
                f"{APP_BASE_URL}/intel/{slug}" for slug in DEMAND_SIGNALS.keys()
            ]
            ping_indexnow(all_urls)
        except Exception:
            pass
        await asyncio.sleep(86400)  # Execution toutes les 24 heures
