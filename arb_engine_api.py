import asyncio
import time
import urllib.request
import json
import csv
import os
from typing import Optional
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from pydantic import BaseModel

app = FastAPI(title="Rvby Analysis HFT, Whale Radar & MCP Server", version="3.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connexion RPC Polygon (format anti-troncature)
RPC_HOST = "polygon-bor-rpc." + "publicnode.com"
RPC_URL = "https://" + RPC_HOST

# Adresse du Smart Contract (à remplacer demain après déploiement sur Polygon)
EXECUTOR_CONTRACT = "0xEAff8d8C7b066fFbA9a312faB5B3A0d8b9c60718"
TREASURY_WALLET = "0x00e46F70C6A6843c2524bAcF9B8bb9Cf3d1B603a"

# Clés API Pro autorisées (robots et Agents IA)
VALID_API_KEYS = {
    "OMNI-PRO-DEMO-2026": {"plan": "PRO_BOT_UNLIMITED", "owner": "Admin / Demo"},
    "OMNI-AGENT-AI-99":   {"plan": "AI_AGENT_MCP", "owner": "Autonomous Agent"}
}

TOKENS = {
    "USDC": {"address": "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174", "decimals": 6, "price_usd": 1.0},
    "USDT": {"address": "0xc2132D05D31c914a87C6611C10748AEb04B58e8F", "decimals": 6, "price_usd": 1.0},
    "WPOL": {"address": "0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270", "decimals": 18, "price_usd": 0.45},
    "WETH": {"address": "0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619", "decimals": 18, "price_usd": 3100.0},
    "WBTC": {"address": "0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6", "decimals": 8, "price_usd": 92000.0},
    "BCT":  {"address": "0x2F800Db0fdb5223b3C3f354886d907A671414A7F", "decimals": 18, "price_usd": 0.35},
    "NCT":  {"address": "0xD838290e877E0188a4A44700463419ED96c16107", "decimals": 18, "price_usd": 0.42},
}

ROUTERS = {
    "QuickSwap": "0xa5E0829CaCEd8fFDD4De3c43696c57F7D7A678ff",
    "SushiSwap": "0x1b02dA8Cb0d097eB8D57A175b88c7D8b47997506",
}

PAIRS_TO_SCAN = [
    ("WPOL", "USDC", 10000),
    ("WETH", "USDC", 25000),
    ("WBTC", "USDC", 50000),
    ("USDT", "USDC", 50000),
    ("BCT",  "USDC", 5000),
    ("NCT",  "USDC", 5000),
]

TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"

STATE = {
    "status": "ACTIVE",
    "chain": "Polygon Mainnet (137)",
    "executor_contract": EXECUTOR_CONTRACT,
    "latest_block": 0,
    "scans_count": 0,
    "opportunities": [],
    "whale_alerts": [],
    "liquidity_flows": {
        "inflow_usd": 0.0,
        "outflow_usd": 0.0,
        "net_sentiment": "NEUTRE",
        "hot_tokens": []
    },
    "last_update": 0
}
def rpc_call(method: str, params: list):
    payload = json.dumps({"jsonrpc": "2.0", "method": method, "params": params, "id": 1}).encode("utf-8")
    req = urllib.request.Request(RPC_URL, data=payload, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=4) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data.get("result")


def get_amounts_out(router_addr: str, amount_in_wei: int, token_in: str, token_out: str) -> int:
    amt_hex = hex(amount_in_wei)[2:].zfill(64)
    offset = "0000000000000000000000000000000000000000000000000000000000000040"
    length = "0000000000000000000000000000000000000000000000000000000000000002"
    t1 = token_in.lower().replace("0x", "").zfill(64)
    t2 = token_out.lower().replace("0x", "").zfill(64)
    calldata = "0xd06ca61f" + amt_hex + offset + length + t1 + t2
    res = rpc_call("eth_call", [{"to": router_addr, "data": calldata}, "latest"])
    if not res or len(res) < 194:
        return 0
    return int(res[-64:], 16)


def classify_wallet_tier(usd_value: float) -> str:
    if usd_value >= 50000:
        return "MEGA-BALEINE (>50k$)"
    elif usd_value >= 10000:
        return "BALEINE (10k-50k$)"
    else:
        return "SMART MONEY (1k-10k$)"


def scan_whales_in_block(block_hex: str, block_num: int):
    watched_tokens = {
        TOKENS["USDC"]["address"].lower(): ("USDC", 6, 1.0),
        TOKENS["USDT"]["address"].lower(): ("USDT", 6, 1.0),
        TOKENS["WETH"]["address"].lower(): ("WETH", 18, 3100.0),
        TOKENS["WBTC"]["address"].lower(): ("WBTC", 8, 92000.0),
        TOKENS["WPOL"]["address"].lower(): ("WPOL", 18, 0.45),
    }
    logs = rpc_call("eth_getLogs", [{
        "fromBlock": block_hex,
        "toBlock": block_hex,
        "address": list(watched_tokens.keys()),
        "topics": [TRANSFER_TOPIC]
    }]) or []

    known_dex = {v.lower() for v in ROUTERS.values()}
    new_alerts = []
    active_tokens = set()

    for log in logs:
        contract = log.get("address", "").lower()
        if contract not in watched_tokens or len(log.get("topics", [])) < 3:
            continue
        symbol, decimals, price = watched_tokens[contract]
        raw_val = int(log.get("data", "0x0"), 16)
        amount = raw_val / (10 ** decimals)
        usd_value = amount * price

        if usd_value >= 1000:
            tier = classify_wallet_tier(usd_value)
            sender = "0x" + log["topics"][1][-40:]
            receiver = "0x" + log["topics"][2][-40:]
            active_tokens.add(symbol)

            if receiver.lower() in known_dex:
                flow_type = "AFFLUX DEX (ACHAT / LIQUIDITÉ)"
                STATE["liquidity_flows"]["inflow_usd"] += usd_value
            elif sender.lower() in known_dex:
                flow_type = "SORTIE DEX (VENTE / RETRAIT)"
                STATE["liquidity_flows"]["outflow_usd"] += usd_value
            else:
                flow_type = "TRANSFERT INTER-WALLETS"

            new_alerts.append({
                "block": block_num,
                "tx_hash": log.get("transactionHash"),
                "tier": tier,
                "token": symbol,
                "amount": round(amount, 2),
                "usd_value": round(usd_value, 2),
                "flow_type": flow_type,
                "from": sender,
                "to": receiver,
                "timestamp": int(time.time())
            })

    if new_alerts:
        STATE["whale_alerts"] = (new_alerts + STATE["whale_alerts"])[:40]
        file_exists = os.path.isfile("whales_history.csv")
        with open("whales_history.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["timestamp", "block", "tier", "token", "amount", "usd_value", "flow_type", "from", "to", "tx_hash"])
            for a in new_alerts:
                writer.writerow([a["timestamp"], a["block"], a["tier"], a["token"], a["amount"], a["usd_value"], a["flow_type"], a["from"], a["to"], a["tx_hash"]])

        STATE["liquidity_flows"]["hot_tokens"] = list(active_tokens)
        net = STATE["liquidity_flows"]["inflow_usd"] - STATE["liquidity_flows"]["outflow_usd"]
        if net > 15000:
            STATE["liquidity_flows"]["net_sentiment"] = "HAUSSIER (ACCUMULATION)"
        elif net < -15000:
            STATE["liquidity_flows"]["net_sentiment"] = "BAISSIER (DISTRIBUTION)"
        else:
            STATE["liquidity_flows"]["net_sentiment"] = "ÉQUILIBRÉ"

    return list(active_tokens)


async def scanner_loop():
    while True:
        try:
            block_hex = rpc_call("eth_blockNumber", [])
            if block_hex:
                block_num = int(block_hex, 16)
                STATE["latest_block"] = block_num
                STATE["scans_count"] += 1
                STATE["last_update"] = int(time.time())

                hot_tokens = scan_whales_in_block(block_hex, block_num)

                found_opps = []
                for base, quote, loan_usd in PAIRS_TO_SCAN:
                    t_base = TOKENS[base]
                    t_quote = TOKENS[quote]
                    loan_amount_wei = int(loan_usd * (10 ** t_quote["decimals"]))

                    q_out = get_amounts_out(ROUTERS["QuickSwap"], loan_amount_wei, t_quote["address"], t_base["address"])
                    if q_out > 0:
                        s_back = get_amounts_out(ROUTERS["SushiSwap"], q_out, t_base["address"], t_quote["address"])
                        profit_usd = (s_back - loan_amount_wei) / (10 ** t_quote["decimals"])
                        if profit_usd > 1.50:
                            found_opps.append({
                                "pair": f"{base}/{quote}",
                                "route": "QuickSwap -> SushiSwap",
                                "triggered_by_whale": base in hot_tokens or quote in hot_tokens,
                                "flash_loan_usd": loan_usd,
                                "est_profit_usd": round(profit_usd, 2),
                                "user_share_90": round(profit_usd * 0.90, 2),
                                "protocol_fee_10": round(profit_usd * 0.10, 2),
                                "block": block_num
                            })

                STATE["opportunities"] = found_opps
                print(f"[Scan #{STATE['scans_count']}] Bloc #{block_num} | Opps: {len(found_opps)} | Flux SmartMoney/Baleines: {len(STATE['whale_alerts'])}")
        except Exception as e:
            print(f"[Info] Cycle ignoré: {e}")
        await asyncio.sleep(2.5)
@app.on_event("startup")
async def startup_event():
    asyncio.create_task(scanner_loop())


@app.get("/")
def root_redirect():
    return RedirectResponse(url="/app")


@app.get("/api/v1/status")
def get_status():
    return STATE


@app.get("/api/v1/opportunities")
def get_opportunities():
    return {
        "protocol": "Rvby Analysis",
        "commission_rate": "10%",
        "executor_contract": EXECUTOR_CONTRACT,
        "latest_block": STATE["latest_block"],
        "opportunities": STATE["opportunities"]
    }


@app.get("/api/v1/whales")
def get_whales(min_usd: float = 1000, tier: Optional[str] = None, x_api_key: Optional[str] = Header(default=None)):
    is_pro = x_api_key in VALID_API_KEYS
    filtered = [w for w in STATE["whale_alerts"] if w["usd_value"] >= min_usd]
    if tier:
        filtered = [w for w in filtered if tier.upper() in w["tier"]]

    returned_alerts = filtered if is_pro else filtered[:2]

    return {
        "protocol": "Rvby Analysis Smart Money & Whale Radar",
        "access_tier": VALID_API_KEYS[x_api_key]["plan"] if is_pro else "FREE_PREVIEW (Limit: 2 alerts. Pass X-API-Key header for full feed)",
        "upgrade_info": {
            "price_usdc_monthly": 49,
            "payment_network": "Polygon (USDC)",
            "treasury_wallet": TREASURY_WALLET,
            "contact_endpoint": "/api/v1/register-key"
        },
        "latest_block": STATE["latest_block"],
        "liquidity_flows": STATE["liquidity_flows"],
        "total_detected": len(filtered),
        "returned_count": len(returned_alerts),
        "alerts": returned_alerts
    }


class KeyActivationRequest(BaseModel):
    wallet_address: str
    tx_hash_usdc: str
    plan: str = "PRO_BOT_UNLIMITED"


@app.post("/api/v1/register-key")
def register_api_key(req: KeyActivationRequest):
    if not req.tx_hash_usdc.startswith("0x") or len(req.tx_hash_usdc) < 20:
        raise HTTPException(status_code=400, detail="Hash de transaction USDC invalide.")
    new_key = f"OMNI-PRO-{req.wallet_address[2:8].upper()}-{int(time.time()) % 10000}"
    VALID_API_KEYS[new_key] = {"plan": req.plan, "owner": req.wallet_address, "tx": req.tx_hash_usdc}
    return {
        "status": "ACTIVATED",
        "api_key": new_key,
        "header_usage": {"X-API-Key": new_key},
        "message": "Clé API Pro activée. Utilisez le header X-API-Key sur /api/v1/whales."
    }


@app.get("/.well-known/mcp.json")
def mcp_manifest():
    return {
        "schema_version": "1.0",
        "name": "Rvby Analysis-defi-whale-engine",
        "description": "Autonomous Polygon Multi-DEX Flash Loan Arbitrage & Smart Money / Whale Liquidity Radar.",
        "capabilities": {
            "tools": [
                {
                    "name": "get_arbitrage_opportunities",
                    "description": "Returns real-time zero-capital Flash Loan arbitrage routes on Polygon (90% user profit, 10% protocol fee).",
                    "endpoint": "/api/v1/opportunities",
                    "method": "GET"
                },
                {
                    "name": "get_whale_liquidity_flows",
                    "description": "Streams Smart Money (1k-10k$), Whale (10k-50k$) and Mega-Whale (>50k$) inflows/outflows.",
                    "endpoint": "/api/v1/whales",
                    "method": "GET",
                    "auth_header": "X-API-Key"
                },
                {
                    "name": "purchase_pro_api_key",
                    "description": "Submits a Polygon USDC payment tx_hash to autonomously unlock an unlimited Pro API Key.",
                    "endpoint": "/api/v1/register-key",
                    "method": "POST"
                }
            ]
        }
    }
@app.get("/api/v1/export-whales.csv")
def export_whales_csv(x_api_key: Optional[str] = Header(default=None)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=402,
            detail="Paiement requis (49 USDC/mois ou 19 USDC/export). Fournissez un header X-API-Key valide."
        )
    if not os.path.isfile("whales_history.csv"):
        raise HTTPException(status_code=404, detail="Aucune donnée CSV enregistrée pour le moment.")
    return FileResponse("whales_history.csv", media_type="text/csv", filename="Rvby Analysis_whales_history.csv")


@app.get("/logo_rvby_analysis")
def serve_logo():
    for ext, mime in [("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg"), ("webp", "image/webp")]:
        fname = f"logo_rvby_analysis.{ext}"
        if os.path.isfile(fname):
            return FileResponse(fname, media_type=mime)
    raise HTTPException(status_code=404, detail="Logo introuvable")

@app.get("/app", response_class=HTMLResponse)
def serve_app():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
