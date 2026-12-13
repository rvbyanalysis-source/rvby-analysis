# ==============================================================================
# RVBY ANALYSIS PROTOCOL v3.1 — POLYGON ENTITY & CROSS-CHAIN INTELLIGENCE
# Zero-RPC In-Memory Labeling (CEX, DeFi, Bridges ETH L1 & Layer 2, Market Makers)
# ==============================================================================

POLYGON_ENTITIES = {
    # 1. CENTRALIZED EXCHANGES (CEX) — PARTIE 1
    "0xf977814e90da44bfa03b6295a0616a897441acec": ("Binance Hot Wallet 8", "CEX"),
    "0x28c6c06298d514db089934071355e5743bf21d60": ("Binance Hot Wallet 14", "CEX"),
    "0x21a31ee1afc51d94c2efccaa2092ad1028285549": ("Binance Hot Wallet 15", "CEX"),
    "0xdfd5293d8e347dfe59e90efd55b2956a1343963d": ("Binance Hot Wallet 16", "CEX"),
    "0x56eddb7aa87536c09ccc2793473599fd21a8b17f": ("Binance Hot Wallet 17", "CEX"),
    "0xe7804c37c13166ff0b37f5ae0bb07a3aebb6e245": ("Binance Polygon Hot", "CEX"),
    "0xba826fec90cefdf6706858e5fbafcb27a290fbe0": ("Binance Custody / Cold", "CEX"),
    "0xa9d1e08c7793af67e9d92fe308d5697fb81d3e43": ("Coinbase Hot Wallet 10", "CEX"),
    "0x71660c4005ba85c37ccec55d0c4493e66fe775d3": ("Coinbase Hot Wallet 1", "CEX"),
    "0x503828976d22510aad0201ac7ec88293211d23da": ("Coinbase Hot Wallet 2", "CEX"),
    "0xddfabcdc4d8ffc6d5beaf154f18b778f892a0740": ("Coinbase Hot Wallet 3", "CEX"),
    "0x3cd751e6b0078be393132286c442345e5dc49699": ("Coinbase Hot Wallet 4", "CEX"),
    "0xb5d85cbf7cb3ee0d56b3bb207d5fc4b82f43f511": ("Coinbase Hot Wallet 5", "CEX"),
    "0xeb2629a2734e272bcc07bda959863f316f4bd4cf": ("Coinbase Hot Wallet 6", "CEX"),
    # 1. CENTRALIZED EXCHANGES (CEX) — PARTIE 2
    "0x267be1c1d684f78cb4f6a176c4911b741e4ffdc0": ("Kraken Hot Wallet 4", "CEX"),
    "0x2910543af39aba0cd09dbb2d50200b3e800a63d2": ("Kraken Hot Wallet 1", "CEX"),
    "0x0a869d79a7052c7f1b55a8ebabbea3420f0d1e13": ("Kraken Hot Wallet 2", "CEX"),
    "0x6cc5f688a315f3dc28a7781717a9a798a59fda7b": ("OKX Hot Wallet", "CEX"),
    "0x236f9f97e0e62388479bf9e5ba4889e46b0273c3": ("OKX Polygon Hot", "CEX"),
    "0xf89d7b9c864f589bbf53a82105107622b35eaa40": ("Bybit Hot Wallet", "CEX"),
    "0x1ab4973a48dc892cd9971ece8e01dcc7688f8f23": ("Bybit Polygon Hot", "CEX"),
    "0x6262998ced04146fa42253a5c0af90ca02dfd2a3": ("Crypto.com Hot Wallet 1", "CEX"),
    "0x46340b20830761efd32832a74d7169b29feb9758": ("Crypto.com Hot Wallet 2", "CEX"),
    "0x72a53cdbbcc1b9efa39c834a540550e23463aacb": ("Crypto.com Polygon Hot", "CEX"),
    "0xd6216fc19db775df9774a6e33526131da7d19a2c": ("KuCoin Hot Wallet 1", "CEX"),
    "0xf16e9b0d03470827a95cdfd0cb8a8a3b46969b91": ("KuCoin Hot Wallet 2", "CEX"),
    "0x1692e170361cefd1eb7240ec13d048fd9af6d667": ("KuCoin Polygon Hot", "CEX"),
    "0x0d0707963952f2fba59dd06f2b425ace40b492fe": ("Gate.io Hot Wallet", "CEX"),
    "0x1c4b70a3968436b9a0a9cf5205c787eb81bb558c": ("Gate.io Polygon Hot", "CEX"),
    "0x0211f3cedbef3143223d3acf0e589747933e8527": ("MEXC Hot Wallet", "CEX"),
    "0x75e89d5979e4f6fba9f97c104c2f0afb3f1dcb88": ("MEXC Polygon Hot", "CEX"),
    "0x1151314c646ce4e0efd76d1af4760ae66a9fe30f": ("Bitfinex Hot Wallet", "CEX"),
    "0x876eabf441b2ee5b5b0554fd502a8e0600950cfa": ("Bitfinex Polygon Hot", "CEX"),
    "0x0d8775f648430679a709e98d2b0cb6250d2887ef": ("Upbit Hot Wallet", "CEX"),
    "0xd24400ae8bfebb18ca49be86258a3c749cf46853": ("Gemini Hot Wallet", "CEX"),
    "0x5f65f7b609678448494de4c87521cdf6cef1e932": ("Gemini Polygon Hot", "CEX"),
    # 2. CROSS-CHAIN BRIDGES (POLYGON <-> ETHEREUM L1 & LAYER 2s)
    "0xa0c68c638235ee32657e8f720a23cec1bfc77c77": ("Polygon PoS Bridge (ETH L1)", "BRIDGE_L1"),
    "0x40ec5b33f54e0e8a33a975908c5ba1c14e5bbbdf": ("Polygon ERC20 Predicate (ETH L1)", "BRIDGE_L1"),
    "0x225f137127d9067788314bc7fcc1f36746a3c3b5": ("Polygon Mintable ERC20 Predicate", "BRIDGE_L1"),
    "0x9295ee1d8c5b022be115a2ad3c30c72e34e7f096": ("Across Protocol SpokePool (L1/L2)", "BRIDGE_L2"),
    "0x69b5c72837769ef1e7c164abc6515dcff217f920": ("Across Protocol V2 Pool", "BRIDGE_L2"),
    "0x45a01e4e04f14f7a4a6702c74187c5f6222033cd": ("Stargate Finance Router (LayerZero)", "BRIDGE_L2"),
    "0x8731d54e9d02c286767d56ac03e8037c07e01e98": ("Stargate USDC Pool (L1/L2)", "BRIDGE_L2"),
    "0x29e38769f23701a2e4a8ef0492e19da4604be62c": ("Stargate USDT Pool (L1/L2)", "BRIDGE_L2"),
    "0x25d8039bb044dc227f741a9e381ca4ceae2e6a70": ("Hop Protocol USDC Bridge (L1/L2)", "BRIDGE_L2"),
    "0x76b22b8c1079a44f1211d867d68b1eda76a635a7": ("Hop Protocol USDT Bridge (L1/L2)", "BRIDGE_L2"),
    "0x553bc791d746767166fa3888432038193ceede5e": ("Hop Protocol WETH Bridge (L1/L2)", "BRIDGE_L2"),
    "0x8f5bbb2bb8c2ee94639e55d5f41de9b4839c1280": ("Synapse Cross-Chain Bridge", "BRIDGE_L2"),
    "0xe535d7f53d167a38770991e89b1089143971103c": ("Celer cBridge Polygon Pool", "BRIDGE_L2"),
    "0x88dcdc47d2f83a99cf0000fdf667a468bb958a78": ("Celer cBridge V2 Router", "BRIDGE_L2"),
    "0x5a58505a96d1dbf8df91cb21b54419fc36e93fde": ("Wormhole Token Bridge (L1/Solana)", "BRIDGE_L1"),
    "0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae": ("LI.FI Cross-Chain Diamond (L1/L2)", "BRIDGE_L2"),
    "0x3a23f943181408eac424116af7b7790c94cb97a5": ("Socket / Bungee Gateway (L1/L2)", "BRIDGE_L2"),
    "0x80c67432656d59144ceff962e8faf8926599bcf8": ("Orbiter Finance Maker 1 (L2)", "BRIDGE_L2"),
    "0xe4edb277e41dc89ab076a1f049f4a3efa700bce8": ("Orbiter Finance Maker 2 (L2)", "BRIDGE_L2"),
    "0xba5ddd1f9d7f570dc94a51479a000e6bce967196": ("Debridge Gate Polygon (L1/L2)", "BRIDGE_L2"),
    "0x0938c63109801ee4043a487af5299416214901a7": ("Allbridge Core Polygon", "BRIDGE_L2"),
    "0xbbbd1bbb4f9b936c3604906d7592a644071de884": ("Rubic Cross-Chain Proxy", "BRIDGE_L2"),
    # 3. MAJOR DEFI PROTOCOLS, DEX ROUTERS & PREDICTION MARKETS
    "0x794a61358d6845594f94dc1db02a252b5b4814ad": ("Aave V3 Polygon Pool", "DEFI"),
    "0x8dff5e27ea6b7ac08ebfdf9eb090f32ee9a30fcf": ("Aave V2 Polygon Pool", "DEFI"),
    "0xba12222222228d8ba445958a75a0704d566bf2c8": ("Balancer V2 Vault (Flash Loans)", "DEFI"),
    "0xa5e0829caced8ffdd4de3c43696c57f7d7a678ff": ("QuickSwap V2 Router", "DEFI"),
    "0xf5b509bb0909a69b1c207e495f687a596c168e12": ("QuickSwap V3 Algebra Router", "DEFI"),
    "0x1b02da8cb0d097eb8d57a175b88c7d8b47997506": ("SushiSwap Polygon Router", "DEFI"),
    "0x68b3465833fb72a70ecdf485e0e4c7bd8665fc45": ("Uniswap V3 SwapRouter02", "DEFI"),
    "0xe592427a0aece92de3edee1f18e0157c05861564": ("Uniswap V3 SwapRouter", "DEFI"),
    "0x3fc91a3afd70395cd496c647d5a6cc9d4b2b7fad": ("Uniswap Universal Router", "DEFI"),
    "0x1111111254eeb25477b68fb85ed929f73a960582": ("1inch V5 Aggregation Router", "DEFI"),
    "0x111111125421ca6dc452d289314280a0f8842a65": ("1inch V6 Aggregation Router", "DEFI"),
    "0xdef1c0ded9bec7f1a1670819833240f027b25eff": ("0x Exchange Proxy Router", "DEFI"),
    "0xdef171fe48cf0115b1d80b88dc8eab59176fee57": ("ParaSwap Augustus V5", "DEFI"),
    "0x6131b5fae19ea4f9d964eac0408e4408b66337b5": ("KyberSwap Meta Aggregation Router", "DEFI"),
    "0x4bfb41d5b3570defd03c39a9a4d8de6bd8b8982e": ("Polymarket CTF Exchange", "DEFI"),
    "0xc5d563a36ae78145c45a50134d48a1215220f80a": ("Polymarket NegRisk CTF Exchange", "DEFI"),
    "0x4d97dcd97ec945f40cf65f87097ace5ea0476045": ("Polymarket Conditional Tokens", "DEFI"),
    "0xf25212e676d1f7f89cd72ffee66158f541246445": ("Compound V3 USDC.e Comet", "DEFI"),
    "0x445fe580ef8d70ff569ab36e80c647af338db351": ("Curve aave3Pool Polygon", "DEFI"),
    "0xc22834581eb6027296f16c499b214290cd526f79": ("Curve crvUSD Pool Polygon", "DEFI"),
    "0x60ae616a2155ee3d9a68541ba4544862310933d4": ("Trader Joe Polygon Router", "DEFI"),
    "0x136acd46c134e8269052c62a67042d6bdedde3c9": ("Gains Network (gTrade) Vault", "DEFI"),
    # 4. AAVE SUPPLY TOKENS, MARKET MAKERS & TREASURIES
    "0x82e64f49ed5ec1bc6e43dad4fc8af9bb3a2312ee": ("Aave V3 aPolUSDC Supply", "DEFI"),
    "0x6ab707aca953edaefbc4fd23ba73294241490620": ("Aave V3 aPolUSDT Supply", "DEFI"),
    "0x078f358208685046a11c85e8ad32895ded33a249": ("Aave V3 aPolWBTC Supply", "DEFI"),
    "0xe50fa9b3c56ffb159cb0fca61f5c9d750e8128c8": ("Aave V3 aPolWETH Supply", "DEFI"),
    "0x6d80113e533a2c0fe82eabd35f1875dcea89ea97": ("Aave V3 aPolWMATIC Supply", "DEFI"),
    "0xdbf5e9c5206d0db70a90108bf936da60221dc080": ("Wintermute Trading 1", "MARKET_MAKER"),
    "0x00000000ae347930bd1e7b0f35588b92280f9e75": ("Wintermute Trading 2", "MARKET_MAKER"),
    "0xf584f8728b874a6a5c7a8d4d387c9aae9172d621": ("Jump Trading Polygon", "MARKET_MAKER"),
    "0x9507c04b10486547584c37bcbd931b2a4fee9a41": ("Jump Crypto Treasury", "MARKET_MAKER"),
    "0x77134cbc06cb00b66f4c7e623d5fdbf6777635ec": ("Cumberland DRW Polygon", "MARKET_MAKER"),
    "0xe8c060f8052e07423f71d445277c61ac5138a2e5": ("Amber Group Polygon", "MARKET_MAKER"),
    "0x5069214011904407510134267070556157803885": ("Polygon Foundation Treasury", "TREASURY"),
    "0xccb04768f3abcf1af1e749085ef67d8ec7c5fdd2": ("Polygon Ecosystem Growth", "TREASURY"),
    "0x55fe002aeff02f77364de339a1292923a15844b8": ("Circle USDC Treasury", "TREASURY"),
    "0x5754284f345afc66a98fbb0a0afe71e0f007b949": ("Tether USDT Treasury", "TREASURY"),
    "0xeaff8d8c7b066ffba9a312fab583a0d8b9c60718": ("Rvby Analysis Protocol v3", "DEFI"),
}
def resolve_entity(address: str):
    if not address:
        return ("Portefeuille Prive", "PRIVATE")
    return POLYGON_ENTITIES.get(address.lower().strip(), ("Portefeuille Prive", "PRIVATE"))


def classify_flow_context(from_addr: str, to_addr: str) -> dict:
    src_name, src_cat = resolve_entity(from_addr)
    dst_name, dst_cat = resolve_entity(to_addr)

    if dst_cat == "CEX":
        intent = "EXCHANGE_DEPOSIT"
        label_fr = f"Depot Exchange ({src_name} -> {dst_name})"
        label_en = f"Exchange Deposit ({src_name} -> {dst_name})"
        bias = "BEARISH_PRESSURE"
    elif dst_cat == "BRIDGE_L1":
        intent = "CROSS_CHAIN_EXIT_L1"
        label_fr = f"Sortie vers Ethereum L1 ({src_name} -> {dst_name})"
        label_en = f"Bridge Out to ETH L1 ({src_name} -> {dst_name})"
        bias = "OUTFLOW_L1"
    elif dst_cat == "BRIDGE_L2":
        intent = "CROSS_CHAIN_EXIT_L2"
        label_fr = f"Migration Layer 2 ({src_name} -> {dst_name})"
        label_en = f"Bridge Out to Layer 2 ({src_name} -> {dst_name})"
        bias = "OUTFLOW_L2"
    elif src_cat in ("CEX", "BRIDGE_L1", "BRIDGE_L2") and dst_cat == "PRIVATE":
        intent = "ACCUMULATION"
        label_fr = f"Accumulation ({src_name} -> {dst_name})"
        label_en = f"Accumulation ({src_name} -> {dst_name})"
        bias = "BULLISH_ACCUMULATION"
    elif dst_cat == "DEFI" or src_cat == "DEFI":
        intent = "DEFI_OPERATION"
        label_fr = f"Operation DeFi ({src_name} -> {dst_name})"
        label_en = f"DeFi Liquidity ({src_name} -> {dst_name})"
        bias = "DEFI_ACTIVE"
    else:
        intent = "WHALE_TRANSFER"
        label_fr = f"Transfert Prive ({src_name} -> {dst_name})"
        label_en = f"Private Transfer ({src_name} -> {dst_name})"
        bias = "NEUTRAL"

    return {
        "from_entity": src_name,
        "from_category": src_cat,
        "to_entity": dst_name,
        "to_category": dst_cat,
        "intent": intent,
        "bias": bias,
        "context_fr": label_fr,
        "context_en": label_en,
    }
# ==============================================================================
# 5. IN-MEMORY SMART MONEY PRESSURE & 24H WHALE RECURRENCE (ZERO-RPC)
# ==============================================================================
import time

WALLET_ACTIVITY_24H = {}  # {address_lower: [timestamps...]}
PRESSURE_EVENTS_1H = []   # [(timestamp, signed_usd_value), ...]


def track_whale_recurrence(from_addr: str, to_addr: str, amount_usd: float) -> dict:
    """Suit la recurrence d'un wallet sur 24h glissantes (detecte les ordres TWAP/Iceberg)."""
    now = time.time()
    cutoff_24h = now - 86400
    max_hits = 1
    active_wallet = ""

    for addr in (from_addr, to_addr):
        if not addr:
            continue
        key = addr.lower().strip()
        _, cat = resolve_entity(key)
        # On mesure la recurrence sur les portefeuilles prives et market makers
        if cat in ("PRIVATE", "MARKET_MAKER"):
            history = [ts for ts in WALLET_ACTIVITY_24H.get(key, []) if ts >= cutoff_24h]
            history.append(now)
            WALLET_ACTIVITY_24H[key] = history[-50:]
            if len(history) > max_hits:
                max_hits = len(history)
                active_wallet = key

    if max_hits >= 2:
        return {
            "is_recurrent": True,
            "hits_24h": max_hits,
            "badge_fr": f"Recurrent ({max_hits}x / 24h)",
            "badge_en": f"Recurrent ({max_hits}x / 24h)",
            "active_wallet": active_wallet,
        }
    return {
        "is_recurrent": False,
        "hits_24h": 1,
        "badge_fr": "Nouveau Wallet",
        "badge_en": "New Wallet",
        "active_wallet": active_wallet,
    }


def update_smart_money_pressure(bias: str, amount_usd: float) -> dict:
    """Calcule le barometre Smart Money Pressure (-100 a +100) sur les 60 dernieres minutes."""
    now = time.time()
    cutoff_1h = now - 3600

    signed_val = 0.0
    if bias == "BULLISH_ACCUMULATION":
        signed_val = float(amount_usd)
    elif bias == "BEARISH_PRESSURE":
        signed_val = -float(amount_usd)
    elif bias == "DEFI_ACTIVE":
        signed_val = float(amount_usd) * 0.35
    elif bias in ("OUTFLOW_L1", "OUTFLOW_L2"):
        signed_val = -float(amount_usd) * 0.25

    if signed_val != 0.0:
        PRESSURE_EVENTS_1H.append((now, signed_val))

    # Nettoyage des evenements de plus d'1 heure
    PRESSURE_EVENTS_1H[:] = [(ts, val) for ts, val in PRESSURE_EVENTS_1H if ts >= cutoff_1h]

    total_abs = sum(abs(val) for _, val in PRESSURE_EVENTS_1H)
    net_flow = sum(val for _, val in PRESSURE_EVENTS_1H)
    score = int(round((net_flow / total_abs) * 100)) if total_abs > 0 else 0

    if score >= 25:
        status_fr = f"ACCUMULATION FORTE (+{score})"
        status_en = f"STRONG ACCUMULATION (+{score})"
    elif score <= -25:
        status_fr = f"PRESSION VENDEUSE CEX ({score})"
        status_en = f"CEX SELL PRESSURE ({score})"
    else:
        status_fr = f"FLUX EQUILIBRE ({score:+d})"
        status_en = f"BALANCED FLOW ({score:+d})"

    return {
        "pressure_score": score,
        "net_pressure_usd_1h": round(net_flow, 2),
        "status_fr": status_fr,
        "status_en": status_en,
        "samples_1h": len(PRESSURE_EVENTS_1H),
    }
