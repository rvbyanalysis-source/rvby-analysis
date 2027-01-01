# ==============================================================================
# RVBY ANALYSIS PROTOCOL v3.3 — AUTONOMOUS WHALE INTELLIGENCE & CSV ENGINE
# ==============================================================================
import csv
import os
import time
from fastapi import APIRouter, HTTPException, Header, Query
from fastapi.responses import FileResponse

v33_intel_router = APIRouter()

INTEL_CSV_PATH = "whale_intelligence_report.csv"

# Memoire d'apprentissage comportemental des Baleines & Mega-Baleines
WHALE_PROFILES = {}

def analyze_and_learn_whale(alert: dict, pressure: dict) -> dict:
    """Analyse l'origine, la destination et met a jour le profil d'apprentissage de la baleine."""
    usd = float(alert.get("usd_value", 0))
    if not (usd >= 10000.0):
        return {}

    now = int(time.time())
    token = alert.get("token", "USDC")
    from_addr = (alert.get("from") or "").lower().strip()
    to_addr = (alert.get("to") or "").lower().strip()
    from_ent = alert.get("from_entity", "Portefeuille Prive")
    to_ent = alert.get("to_entity", "Portefeuille Prive")
    intent = alert.get("intent", "WHALE_TRANSFER")

    actor = from_addr if "Portefeuille" in from_ent else (to_addr if "Portefeuille" in to_ent else from_addr)
    if not actor:
        actor = "unknown_whale"

    prof = WHALE_PROFILES.setdefault(actor, {
        "inflow_usd": 0.0,
        "outflow_usd": 0.0,
        "tx_count": 0,
        "origins": [],
        "destinations": [],
        "last_seen": now,
        "conviction_score": 50
    })

    prof["tx_count"] += 1
    prof["last_seen"] = now
    if from_ent not in prof["origins"]:
        prof["origins"] = (prof["origins"] + [from_ent])[-10:]
    if to_ent not in prof["destinations"]:
        prof["destinations"] = (prof["destinations"] + [to_ent])[-10:]

    if intent in ("ACCUMULATION", "DEFI_OPERATION"):
        prof["inflow_usd"] += usd
        direction = "ACCUMULATION / DEFI"
    elif intent in ("EXCHANGE_DEPOSIT", "CROSS_CHAIN_EXIT_L1", "CROSS_CHAIN_EXIT_L2"):
        prof["outflow_usd"] += usd
        direction = "DISTRIBUTION / SORTIE"
    else:
        prof["inflow_usd"] += usd * 0.5
        direction = "MOUVEMENT STRATEGIQUE"

    net_bias = prof["inflow_usd"] - prof["outflow_usd"]
    bonus = 15 if net_bias > 25000 else (-15 if net_bias <= -25000 else 0)
    raw_score = 50 + int(min(30, prof["tx_count"] * 4)) + bonus
    prof["conviction_score"] = max(5, min(99, raw_score))

    analysis_summary = (
        f"[{alert.get('tier')}] {direction} de ${usd:,.0f} {token} | "
        f"Origine: {from_ent} -> Destination: {to_ent} | "
        f"Historique Wallet: {prof['tx_count']} ops (Net: ${net_bias:+,.0f}) | "
        f"Score Conviction IA: {prof['conviction_score']}/100"
    )

    file_exists = os.path.isfile(INTEL_CSV_PATH)
    with open(INTEL_CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                "timestamp", "date_utc", "tier", "token", "usd_value",
                "origin_entity", "destination_entity", "intent",
                "actor_wallet", "wallet_tx_count_session", "wallet_net_flow_usd",
                "ai_conviction_score", "market_pressure_score", "ai_diagnostic", "tx_hash"
            ])
        writer.writerow([
            now,
            time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(now)),
            alert.get("tier"),
            token,
            round(usd, 2),
            from_ent,
            to_ent,
            intent,
            actor,
            prof["tx_count"],
            round(net_bias, 2),
            prof["conviction_score"],
            pressure.get("pressure_score", 0),
            analysis_summary,
            alert.get("tx_hash", "")
        ])

    return {
        "actor_wallet": actor,
        "conviction_score": prof["conviction_score"],
        "wallet_tx_count": prof["tx_count"],
        "wallet_net_flow_usd": round(net_bias, 2),
        "ai_diagnostic": analysis_summary
    }

@v33_intel_router.get("/api/v1/admin/intelligence.csv")
def download_admin_intelligence_csv(admin_secret: str = Query(default="")):
    """Telechargement direct et gratuit du CSV d'analyse IA pour l'Administrateur."""
    expected = os.getenv("ADMIN_SECRET_KEY", "rvby_admin_2026")
    if admin_secret != expected:
        raise HTTPException(status_code=403, detail="Acces Admin refuse.")
    if not os.path.isfile(INTEL_CSV_PATH):
        raise HTTPException(status_code=404, detail="Aucune donnee d'analyse enregistree pour le moment.")
    return FileResponse(INTEL_CSV_PATH, media_type="text/csv", filename="rvby_whale_intelligence_admin.csv")

@v33_intel_router.get("/api/v1/pro/intelligence.csv")
def download_pro_intelligence_csv(x_api_key: str = Header(default="")):
    """Telechargement du CSV d'analyse comportementale IA pour les acheteurs / abonnes API Pro."""
    if not x_api_key or len(x_api_key.strip()) <= 11:
        raise HTTPException(status_code=401, detail="Cle API Pro requise (49,66 USDC) pour telecharger le rapport CSV IA.")
    if not os.path.isfile(INTEL_CSV_PATH):
        raise HTTPException(status_code=404, detail="Rapport CSV IA en cours de generation.")
    return FileResponse(INTEL_CSV_PATH, media_type="text/csv", filename="rvby_whale_intelligence_pro.csv")

@v33_intel_router.get("/api/v1/intelligence/top-whales")
def get_top_learned_whales():
    """Retourne les profils de baleines les plus actifs appris par l'agent."""
    ranked = sorted(WHALE_PROFILES.items(), key=lambda x: x[1]["inflow_usd"] + x[1]["outflow_usd"], reverse=True)[:15]
    return {
        "learned_wallets_count": len(WHALE_PROFILES),
        "top_profiles": [{"wallet": w, **data} for w, data in ranked]
    }
