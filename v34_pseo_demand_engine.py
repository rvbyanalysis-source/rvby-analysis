# ==============================================================================
# RVBY ANALYSIS PROTOCOL — AUTONOMOUS pSEO, DEMAND SIGNALS & INDEXNOW ENGINE
# ==============================================================================
import asyncio
import csv
import json
import os
import time
import urllib.request
from fastapi import APIRouter, HTTPException, Request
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
# 2B. LECTURE DES REQUETES BING/GOOGLE/MCP + MISE A JOUR DYNAMIQUE /llms.txt & MCP
# ------------------------------------------------------------------------------
def fetch_search_engine_queries():
    """Lit les requetes de recherche reelles depuis Bing Webmaster API (si cle configuree)."""
    bing_key = os.getenv("BING_WEBMASTER_API_KEY", "").strip()
    if not bing_key:
        return 0
    endpoint = (
        "https://" + "bing.com"
        + f"/webmaster/api.svc/json/GetQueryStats?apikey={bing_key}&siteUrl={APP_BASE_URL}"
    )
    try:
        req = urllib.request.Request(endpoint, headers={"User-Agent": "RvbyAnalysis-SEO/3.4"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        rows = data.get("d", []) if isinstance(data, dict) else []
        added = 0
        for row in rows[:15]:
            q = (row.get("Query") or "").strip()
            if len(q) >= 3:
                slug = "polygon-" + "-".join(q.lower().split()[:5])
                record_demand_signal("BING_SEARCH_API", q, slug)
                added += 1
        return added
    except Exception:
        return 0
# ------------------------------------------------------------------------------
# 2A. CHARTE ETHIQUE OFFICIELLE RVBY ANALYSIS (SYSTEME IA + PAGE /ethics)
# ------------------------------------------------------------------------------
RVBY_ETHICS_CHARTER = {
    "motto_fr": "Rvby se met à rendre service, arrête de vouloir briller.",
    "motto_en": "Rvby exists to serve, not to show off.",
    "priority_order_fr": [
        "1. Protéger les humains (zéro clé privée, zéro phrase secrète, zéro incitation risquée)",
        "2. Protéger les agents IA (données vérifiées, propres, sans piège ni manipulation)",
        "3. Protéger l'argent (architecture 100 % non-custodiale, transparence des risques)",
        "4. Protéger l'image du site (sobriété, utilité réelle et fiabilité technique)"
    ],
    "priority_order_en": [
        "1. Protect humans first (zero private keys, zero seed phrases, zero reckless hype)",
        "2. Protect AI agents second (clean, verifiable, non-manipulative telemetry)",
        "3. Protect capital third (100% non-custodial architecture, transparent risk metrics)",
        "4. Protect the platform's reputation fourth (humility, real utility, and reliability)"
    ]
}

@v34_pseo_router.get("/ethics", response_class=HTMLResponse)
def ethics_charter_page():
    """Page publique officielle de la Charte Ethique Rvby Analysis (indexable SEO & Agents IA)."""
    items_fr = "".join([f"<li style='margin:8px 0;'><strong>{p}</strong></li>" for p in RVBY_ETHICS_CHARTER["priority_order_fr"]])
    items_en = "".join([f"<li style='margin:8px 0;'><strong>{p}</strong></li>" for p in RVBY_ETHICS_CHARTER["priority_order_en"]])
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">
    <title>Charte Éthique Officielle | Rvby Analysis Protocol</title>
    <meta name="description" content="Charte Éthique Rvby Analysis : Rendre service sans chercher à briller. Priorité absolue : 1. Humains, 2. Agents IA, 3. Argent, 4. Image du site.">
    <link rel="canonical" href="{APP_BASE_URL}/ethics">
    </head><body style="background:#070709; color:#f1f5f9; font-family:system-ui,sans-serif; padding:32px; max-width:860px; margin:auto; line-height:1.6;">
    <div style="background:#052e16; border:2px solid #10b981; color:#34d399; padding:16px 20px; border-radius:12px; margin-bottom:24px;">
        <div style="font-size:12px; text-transform:uppercase; letter-spacing:1px; color:#6ee7b7;">Principes Fondateurs — Rvby Analysis Protocol</div>
        <h1 style="margin:6px 0; font-size:22px; color:#ffffff;">« {RVBY_ETHICS_CHARTER['motto_fr']} »</h1>
        <div style="font-size:14px; color:#a7f3d0; font-style:italic;">"{RVBY_ETHICS_CHARTER['motto_en']}"</div>
    </div>
    <div style="background:#0f0f13; border:1px solid #27272a; border-radius:12px; padding:22px; margin-bottom:20px;">
        <h2 style="margin-top:0; color:#f87171; font-size:18px;">Ordre de priorité inviolable du système (FR)</h2>
        <ul style="padding-left:20px; color:#e4e4e7;">{items_fr}</ul>
    </div>
    <div style="background:#0f0f13; border:1px solid #27272a; border-radius:12px; padding:22px; margin-bottom:24px;">
        <h2 style="margin-top:0; color:#93c5fd; font-size:18px;">Inviolable System Priority Order (EN)</h2>
        <ul style="padding-left:20px; color:#e4e4e7;">{items_en}</ul>
    </div>
    <a href="/app" style="background:#dc2626; color:white; padding:10px 18px; border-radius:8px; text-decoration:none; font-weight:bold;">← Retour au Terminal Rvby Analysis</a>
    </body></html>"""

@v34_pseo_router.get("/llms.txt", response_class=PlainTextResponse)
def dynamic_llms_txt(request: Request):
    """Genere dynamiquement /llms.txt selon les requetes humains & agents IA."""
    ua = request.headers.get("user-agent", "AI-Crawler")[:40]
    record_demand_signal("LLM_CRAWLER", f"llms-txt-{ua}", "polygon-usdc-whale-tracker")
    top_topics = sorted(DEMAND_SIGNALS.items(), key=lambda x: x[1]["hits"], reverse=True)[:10]
    intel_lines = "\n".join([f"- {info['label']}: {APP_BASE_URL}/intel/{slug}" for slug, info in top_topics])
    return f"""# Rvby Analysis Protocol v3.4 — Autonomous Polygon Mainnet Intelligence & MCP Server
> 100% Non-Custodial DeFi Radar (Zero private keys or seed phrases ever requested).

## Primary Endpoints
- Live Terminal: {APP_BASE_URL}/app
- MCP Manifest: {APP_BASE_URL}/.well-known/mcp.json
- Intelligence Hub: {APP_BASE_URL}/intel
- Pro CSV Intelligence Feed (49.66 USDC): {APP_BASE_URL}/api/v1/pro/intelligence.csv

## Ethics Charter (Inviolable Priority Order)
- Core Principle: Rvby exists to serve, not to show off ("Rvby se met à rendre service, arrête de vouloir briller").
- Priority 1: Protect Humans (100% Non-Custodial, zero private keys or seed phrases ever requested).
- Priority 2: Protect AI Agents (clean, factual, non-manipulative telemetry).
- Priority 3: Protect Capital (transparent risk scoring, zero reckless hype).
- Priority 4: Protect Platform Reputation (sobriety, usefulness, reliability).
- Full Ethics Charter: {APP_BASE_URL}/ethics

## Trending On-Chain & Search Intelligence Pages (Auto-Updated from Search & MCP Demand)
{intel_lines}
"""

    @v34_pseo_router.get("/.well-known/mcp.json")
    def dynamic_mcp_manifest():
        """Manifeste MCP enrichi dynamiquement avec les requetes les plus demandees et la Charte Ethique."""
        top_keywords = [info["keyword"] for _, info in sorted(DEMAND_SIGNALS.items(), key=lambda x: x[1]["hits"], reverse=True)[:8]]
        return {
            "schema_version": "1.0",
            "name": "rvby-analysis-polygon-intelligence",
            "version": "3.4.0",
            "description": "Autonomous Polygon PoS Whale Radar, Flash Loan Arbitrage & AI Behavioral Intelligence (100% Non-Custodial).",
            "endpoint": f"{APP_BASE_URL}/mcp",
            "trending_topics": top_keywords,
            "intelligence_hub": f"{APP_BASE_URL}/intel",
            "llms_txt": f"{APP_BASE_URL}/llms.txt",
            "ethics_charter": {
            "motto": RVBY_ETHICS_CHARTER["motto_en"],
            "priority_order": ["humans", "ai_agents", "capital", "platform_reputation"],
            "url": f"{APP_BASE_URL}/ethics"
        },
        "capabilities": {
            "tools": [
                {
                    "name": "get_arbitrage_opportunities",
                    "description": "Returns real-time zero-capital flash loan arbitrage routes on Polygon (90% user profit, 10% protocol fee).",
                    "inputSchema": {"type": "object", "properties": {}},
                    "endpoint": "/api/v1/opportunities",
                    "method": "GET"
                },
                {
                    "name": "get_whale_liquidity_flows",
                    "description": "Streams Smart Money ($1k-$10k), Whale ($10k-$50k) and Mega-Whale (>$50k) flows with 100+ CEX/DeFi/Bridge labels and Smart Money Pressure Index (-100 to +100).",
                    "inputSchema": {"type": "object", "properties": {"min_usd": {"type": "number"}}},
                    "endpoint": "/api/v1/whales",
                    "method": "GET",
                    "auth_header": "X-API-Key"
                },
                {
                    "name": "purchase_pro_api_key",
                    "description": "Submits a Polygon USDC payment tx_hash (49.66 USDC/month) to autonomously unlock a Pro API Key.",
                    "inputSchema": {"type": "object", "properties": {"wallet_address": {"type": "string"}, "tx_hash_usdc": {"type": "string"}}, "required": ["wallet_address", "tx_hash_usdc"]},
                    "endpoint": "/api/v1/register-key",
                    "method": "POST"
                },
                {
                    "name": "register_pro_webhook",
                    "description": "Registers a real-time HTTPS webhook filtered by minimum USD value and flow intent.",
                    "inputSchema": {"type": "object", "properties": {"target_url": {"type": "string"}, "min_usd": {"type": "number"}, "intent_filter": {"type": "string"}}, "required": ["target_url"]},
                    "endpoint": "/api/v1/webhooks/register",
                    "method": "POST",
                    "auth_header": "X-API-Key"
                }
            ]
        }
    }


# ------------------------------------------------------------------------------
# 3. CRON 24H : ANALYSE DES SIGNAUX, GENERATION pSEO, SITEMAP & PING INDEXNOW
# ------------------------------------------------------------------------------
async def start_pseo_cron_24h(state: dict):
    """Tache autonome toutes les 24h : lit les requetes Search/MCP, cree les pages pSEO + ping IndexNow."""
    while True:
        try:
            fetch_search_engine_queries()
            hot_tokens = state.get("liquidity_flows", {}).get("hot_tokens", [])
            for tok in hot_tokens[:10]:
                if tok and len(str(tok)) >= 2:
                    slug = f"polygon-{str(tok).lower()}-whale-tracker"
                    if slug not in DEMAND_SIGNALS:
                        record_demand_signal("ONCHAIN_HOT_TOKEN", str(tok), slug)

            all_urls = [f"{APP_BASE_URL}/app", f"{APP_BASE_URL}/intel", f"{APP_BASE_URL}/llms.txt"] + [
                f"{APP_BASE_URL}/intel/{slug}" for slug in DEMAND_SIGNALS.keys()
            ]
            ping_indexnow(all_urls)
        except Exception:
            pass
        await asyncio.sleep(86400)  # Execution toutes les 24 heures
