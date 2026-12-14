# ==============================================================================
# RVBY ANALYSIS PROTOCOL v3.2 — PRO API WEBHOOKS & EMBEDDABLE WHALE WIDGET
# Local Module Ready for Integration (Zero Extra RPC Calls)
# ==============================================================================
import json
import time
import urllib.request
from fastapi import APIRouter, HTTPException, Header
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

v32_router = APIRouter()

# Stockage des webhooks actifs : {webhook_id: {...}}
PRO_WEBHOOKS = {}

class WebhookRegisterRequest(BaseModel):
    target_url: str
    min_usd: float = 10000.0
    intent_filter: str = "ALL"  # ALL, EXCHANGE_DEPOSIT, ACCUMULATION, CROSS_CHAIN_EXIT_L1, CROSS_CHAIN_EXIT_L2, DEFI_OPERATION

def dispatch_pro_webhooks(alert: dict, pressure: dict):
    """Envoie l'alerte JSON qualifiee aux abonnes API Pro ayant un webhook correspondant."""
    if not PRO_WEBHOOKS:
        return
    amt = float(alert.get("usd_value", 0))
    intent = alert.get("intent", "WHALE_TRANSFER")

    for wh_id, cfg in list(PRO_WEBHOOKS.items()):
        if amt < cfg["min_usd"]:
            continue
        if cfg["intent_filter"] != "ALL" and cfg["intent_filter"] != intent:
            continue
        payload = json.dumps({
            "protocol": "Rvby Analysis v3.2",
            "event": "WHALE_ALERT_QUALIFIED",
            "alert": alert,
            "smart_money_pressure": pressure,
            "sent_at": int(time.time())
        }).encode("utf-8")
        try:
            req = urllib.request.Request(
                cfg["target_url"],
                data=payload,
                headers={"Content-Type": "application/json", "User-Agent": "RvbyAnalysis-Webhook/3.2"}
            )
            urllib.request.urlopen(req, timeout=4)
            cfg["deliveries"] += 1
        except Exception:
            cfg["errors"] += 1
@v32_router.post("/api/v1/webhooks/register")
def register_pro_webhook(req: WebhookRegisterRequest, x_api_key: str = Header(default="")):
    """Permet aux clients API Pro (49.66 USDC) et Agents IA d'enregistrer un webhook temps reel."""
    if not x_api_key or len(x_api_key.strip()) < 12:
        raise HTTPException(status_code=401, detail="Cle API Pro requise (X-API-Key). Activez votre cle pour 49,66 USDC.")
    if not req.target_url.startswith("https://"):
        raise HTTPException(status_code=400, detail="L'URL du webhook doit commencer par https://")

    wh_id = f"wh_{int(time.time())}_{len(PRO_WEBHOOKS) + 1}"
    PRO_WEBHOOKS[wh_id] = {
        "api_key_prefix": x_api_key[:8] + "...",
        "target_url": req.target_url.strip(),
        "min_usd": max(1000.0, float(req.min_usd)),
        "intent_filter": req.intent_filter.upper().strip(),
        "deliveries": 0,
        "errors": 0,
        "created_at": int(time.time())
    }
    return {
        "ok": True,
        "webhook_id": wh_id,
        "filter": PRO_WEBHOOKS[wh_id],
        "message": "Webhook API Pro enregistre avec succes."
    }

@v32_router.get("/widget/whales", response_class=HTMLResponse)
def embeddable_whale_widget():
    """Mini-widget HTML autonome integrable via <iframe> sur tout site ou blog crypto."""
    app_link = "https://rvby-analysis.onrender.com/app"
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Rvby Analysis — Live Polygon Whale Widget</title>
<style>
  body {{ margin:0; padding:12px; background:#0b1120; color:#f8fafc; font-family:system-ui,-apple-system,sans-serif; }}
  .box {{ border:1px solid #1e293b; border-radius:12px; padding:12px; background:#0f172a; }}
  .hdr {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; font-size:13px; }}
  .badge {{ background:#0284c7; color:#fff; padding:2px 8px; border-radius:999px; font-weight:600; font-size:11px; }}
  .row {{ display:flex; justify-content:space-between; padding:7px 0; border-top:1px solid #1e293b; font-size:12px; }}
  .amt {{ font-weight:700; color:#38bdf8; }}
  .ftr {{ margin-top:10px; text-align:right; font-size:11px; }}
  .ftr a {{ color:#38bdf8; text-decoration:none; font-weight:600; }}
</style>
</head>
<body>
<div class="box">
  <div class="hdr">
    <strong>💎 Rvby Analysis — Live Polygon Whales</strong>
    <span class="badge" id="smp">LIVE</span>
  </div>
  <div id="rows"><div style="color:#94a3b8;font-size:12px;">Chargement des flux Polygon...</div></div>
  <div class="ftr"><a href="{app_link}" target="_blank" rel="noopener">Powered by Rvby Analysis Protocol →</a></div>
</div>
<script>
async function loadWidget() {{
  try {{
    const r = await fetch('/api/v1/status');
    const d = await r.json();
    const smp = d.liquidity_flows && d.liquidity_flows.smart_money_pressure;
    if (smp && smp.status_en) document.getElementById('smp').innerText = smp.status_en;
    const list = (d.whale_alerts || []).slice(0, 3);
    if (!list.length) return;
    document.getElementById('rows').innerHTML = list.map(w => `
      <div class="row">
        <span><strong>${{w.token}}</strong> • ${{w.flow_type}}</span>
        <span class="amt">$$${{Number(w.usd_value).toLocaleString()}}</span>
      </div>
    `).join('');
  }} catch (e) {{}}
}}
loadWidget();
setInterval(loadWidget, 10000);
</script>
</body>
</html>"""
