# ==============================================================================
# RVBY ANALYSIS PROTOCOL v3.3 — GROWTH AUTOMATION, BLUESKY, WAITLIST & SEO
# ==============================================================================
import asyncio
import base64
import csv
import json
import os
import time
import urllib.request
from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse, Response
from pydantic import BaseModel

v33_growth_router = APIRouter()

WAITLIST_CSV = "waitlist_users.csv"
WAITLIST_CACHE = []

APP_BASE_URL = "https://" + "rvby-analysis" + ".onrender.com"

class WaitlistSignup(BaseModel):
    contact: str  # Email ou adresse wallet 0x...
    role: str = "Trader"  # Trader, AI Agent Builder, Liquidity Provider

# ------------------------------------------------------------------------------
# 1. LISTE D'ATTENTE VIP (ANTI-SATURATION BANDE PASSANTE)
# ------------------------------------------------------------------------------
@v33_growth_router.post("/api/v1/waitlist")
def join_waitlist(entry: WaitlistSignup):
    contact = entry.contact.strip()
    if len(contact) < 5:
        raise HTTPException(status_code=400, detail="Veuillez entrer un email valide ou une adresse wallet 0x...")
    now = int(time.time())
    if contact not in WAITLIST_CACHE:
        WAITLIST_CACHE.append(contact)
        file_exists = os.path.isfile(WAITLIST_CSV)
        with open(WAITLIST_CSV, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if not file_exists:
                w.writerow(["timestamp", "date_utc", "contact", "role"])
            w.writerow([now, time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(now)), contact, entry.role])
    return {
        "ok": True,
        "position": len(WAITLIST_CACHE),
        "message": "Inscription confirmee sur la liste d'attente prioritaire Rvby Analysis."
    }

@v33_growth_router.get("/api/v1/waitlist/stats")
def waitlist_stats(active_visitors: int = 1):
    max_free_slots = int(os.getenv("MAX_CONCURRENT_FREE_SLOTS", "45"))
    return {
        "waitlist_count": len(WAITLIST_CACHE),
        "high_demand_mode": active_visitors > max_free_slots,
        "max_free_slots": max_free_slots
    }

# ------------------------------------------------------------------------------
# 2. ROUTES SEO : /robots.txt & /sitemap.xml
# ------------------------------------------------------------------------------
@v33_growth_router.get("/robots.txt", response_class=PlainTextResponse)
def robots_txt():
    return f"User-agent: *\nAllow: /\nSitemap: {APP_BASE_URL}/sitemap.xml\n"

@v33_growth_router.get("/sitemap.xml")
def sitemap_xml():
    from v34_pseo_demand_engine import DEMAND_SIGNALS
    urls = ["/app", "/intel", "/ethics", "/widget/whales", "/.well-known/mcp.json", "/llms.txt"] + [
    f"/intel/{s}" for s in DEMAND_SIGNALS.keys()
]
    items = "".join([f"<url><loc>{APP_BASE_URL}{u}</loc><changefreq>hourly</changefreq><priority>0.9</priority></url>" for u in urls])
    ns = "http://" + "www.sitemaps.org" + "/schemas/sitemap/0.9"
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="{ns}">{items}</urlset>'
    return Response(content=xml, media_type="application/xml")


# ------------------------------------------------------------------------------
# 3. DIFFUSION AUTOMATIQUE BLUESKY (AT PROTOCOL)
# ------------------------------------------------------------------------------
def post_to_bluesky(text: str):
    handle = os.getenv("BLUESKY_HANDLE", "").strip()
    app_pwd = os.getenv("BLUESKY_APP_PASSWORD", "").strip()
    if not handle or not app_pwd:
        return False
    login_url = "https://" + "bsky.social" + "/xrpc/com.atproto.server.createSession"
    post_url = "https://" + "bsky.social" + "/xrpc/com.atproto.repo.createRecord"
    try:
        login_req = urllib.request.Request(
            login_url,
            data=json.dumps({"identifier": handle, "password": app_pwd}).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(login_req, timeout=8) as resp:
            session = json.loads(resp.read().decode("utf-8"))
        jwt = session.get("accessJwt")
        did = session.get("did")
        if not jwt or not did:
            return False

        record = {
            "repo": did,
            "collection": "app.bsky.feed.post",
            "record": {
                "$type": "app.bsky.feed.post",
                "text": text[:295],
                "createdAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            }
        }
        post_req = urllib.request.Request(
            post_url,
            data=json.dumps(record).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {jwt}"}
        )
        urllib.request.urlopen(post_req, timeout=8)
        return True
    except Exception:
        return False

# ------------------------------------------------------------------------------
# 3B. DIFFUSION AUTOMATIQUE DISCORD (WEBHOOK)
# ------------------------------------------------------------------------------
def post_to_discord(text: str):
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL", "").strip()
    if not webhook_url:
        return False
    try:
        payload = {
            "username": "Rvby Whale Radar",
            "content": text[:1950]
        }
        req = urllib.request.Request(
            webhook_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "User-Agent": "RvbyAnalysis-Bot/3.3"},
            method="POST"
        )
        urllib.request.urlopen(req, timeout=8)
        return True
    except Exception:
        return False


# ------------------------------------------------------------------------------
# 4. RAPPORT QUOTIDIEN GITHUB PERFORMANCE.md & ARTICLE DEV.TO TOUS LES 14 JOURS
# ------------------------------------------------------------------------------
def update_github_performance_md(state: dict, learned_count: int):
    gh_token = os.getenv("GITHUB_TOKEN", "").strip()
    repo = os.getenv("GITHUB_REPO", "rvbyanalysis-source/rvby-analysis").strip()
    if not gh_token:
        return False

    date_str = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    flows = state.get("liquidity_flows", {})
    smp = flows.get("smart_money_pressure", {})
    md_content = f"""# Rvby Analysis Protocol v3.3 — Daily On-Chain Performance Report

**Last Autonomous Update:** `{date_str}`

## Live Polygon Mainnet Telemetry
- **Blocks Scanned:** `{state.get('scans_count', 0):,}`
- **Active Flash Loan Routes Detected:** `{len(state.get('opportunities', []))}`
- **Recent Whale & Smart Money Alerts Buffered:** `{len(state.get('whale_alerts', []))}`
- **Whale Profiles Learned by AI Engine:** `{learned_count}`
- **1h Smart Money Pressure Score:** `{smp.get('status_en', 'BALANCED FLOW (+0)')}`

## Infrastructure & Zero-Custody Guarantee
- **Smart Contract (Polygon PoS):** `0xEAff8d8c7b066ffbA9a312faB583a0d8b9c60718`
- **Security Policy:** 100% Non-Custodial — Zero private keys or seed phrases ever requested.
- **Live Terminal:** {APP_BASE_URL}/app
"""
    api_url = "https://" + "https://github.com" + f"/repos/{repo}/contents/PERFORMANCE.md"
    headers = {
        "Authorization": f"token {gh_token}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "RvbyAnalysis-Bot/3.3"
    }
    try:
        sha = None
        try:
            get_req = urllib.request.Request(api_url, headers=headers)
            with urllib.request.urlopen(get_req, timeout=8) as r:
                sha = json.loads(r.read().decode("utf-8")).get("sha")
        except Exception:
            pass

        payload = {
            "message": f"chore(telemetry): update daily PERFORMANCE.md ({date_str})",
            "content": base64.b64encode(md_content.encode("utf-8")).decode("utf-8")
        }
        if sha:
            payload["sha"] = sha

        put_req = urllib.request.Request(api_url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="PUT")
        urllib.request.urlopen(put_req, timeout=10)
        return True
    except Exception:
        return False

def publish_biweekly_devto_report(state: dict, learned_count: int):
    devto_key = os.getenv("DEVTO_API_KEY", "").strip()
    if not devto_key:
        return False

    date_title = time.strftime("%B %d, %Y", time.gmtime())
    flows = state.get("liquidity_flows", {})
    smp = flows.get("smart_money_pressure", {})
    body_md = f"""## Polygon Mainnet Smart Money & Flash Loan Bi-Weekly Report ({date_title})

Our autonomous **Rvby Analysis Protocol v3.3** agent continuously monitors Polygon PoS blocks for zero-capital flash loan arbitrage and institutional whale flows.

### Key Telemetry Highlights
* **Total Polygon Blocks Scanned:** `{state.get('scans_count', 0):,}`
* **Unique Whale Wallets Profiled by AI:** `{learned_count}`
* **Current 1h Smart Money Pressure:** `{smp.get('status_en', 'BALANCED FLOW (+0)')}`

### Live Embeddable Polygon Whale Feed
<iframe src="{APP_BASE_URL}/widget/whales" width="100%" height="230" frameborder="0"></iframe>

* Explore the live terminal: {APP_BASE_URL}/app
* Zero-custody guarantee: **We never ask for private keys or seed phrases.**
"""
    payload = {
        "article": {
            "title": f"Polygon Whale & Flash Loan Intelligence Report — {date_title} (Rvby Analysis v3.3)",
            "published": True,
            "body_markdown": body_md,
            "tags": ["web3", "defi", "ai", "python"]
        }
    }
    devto_api_url = "https://" + "dev.to" + "/api/articles"
    try:
        req = urllib.request.Request(
            devto_api_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "api-key": devto_key, "User-Agent": "RvbyAnalysis-Bot/3.3"},
            method="POST"
        )
        urllib.request.urlopen(req, timeout=10)
        return True
    except Exception:
        return False

async def start_v33_growth_scheduler(state: dict, whale_profiles: dict):
    """Tache de fond : met a jour GitHub PERFORMANCE.md chaque 24h et publie sur Dev.to tous les 14 jours."""
    last_gh_day = -1
    last_devto_ts = 0
    while True:
        await asyncio.sleep(300)
        now = time.time()
        current_day = time.gmtime(now).tm_yday
        if current_day != last_gh_day:
            if update_github_performance_md(state, len(whale_profiles)):
                last_gh_day = current_day
        if now - last_devto_ts >= 14 * 86400:
            if publish_biweekly_devto_report(state, len(whale_profiles)):
                last_devto_ts = now
