# 💎 Rvby Analysis Protocol v3.4 — Multi-DEX Flash Loan Arbitrage, Whale Radar & MCP Server
[![Rvby Analysis — Polygon Whale Radar & Flash Loan Arbitrage MCP connector – tool definition quality and endpoint health on Glama](https://glama.ai/mcp/connectors/com.onrender.rvby-analysis/rvby-analysis-polygon-whale-radar-and-flash-loan-arbitrage/badges/score.svg)](https://glama.ai/mcp/connectors/com.onrender.rvby-analysis/rvby-analysis-polygon-whale-radar-and-flash-loan-arbitrage)
[![Polygon Mainnet](https://shields.io)](https://polygonscan.com)
[![MCP Ready](https://shields.io)](https://rvby-analysis.onrender.com//.well-known/mcp.json)
[![Verified Contract](https://shields.io)](https://polygonscan.com)

**Rvby Analysis** is a hybrid decentralized finance (DeFi) and AI-native liquidity intelligence protocol deployed on **Polygon Mainnet**. It provides human traders, algorithmic bots, and autonomous AI Agents (Claude, ChatGPT, ElizaOS, LangChain) with real-time **Smart Money & Whale tracking**, **zero-capital Flash Loan arbitrage**, and **autonomous on-chain USDC API provisioning**.

---

## 🌐 Live Endpoints

| Interface / Endpoint | URL | Description |
| :--- | :--- | :--- |
| **Web Terminal (FR / ENG)** | `https://rvby-analysis.onrender.com/app` | Live dashboard, Multi-DEX arbitrage scanner & Whale radar |
| **MCP Manifest (AI Agents)** | `https://rvby-analysis.onrender.com/.well-known/mcp.json` | Model Context Protocol discovery manifest |
| **LLMs Documentation** | `https://rvby-analysis.onrender.com/llms.txt` | AI-readable protocol & pricing specification |
| **Whale & Smart Money API** | `https://rvby-analysis.onrender.com//api/v1/whales?min_usd=1000` | Real-time Polygon block liquidity movements |
| **Historical CSV Export** | `https://rvby-analysis.onrender.com/api/v1/export-whales.csv` | Backtesting dataset (requires `X-API-Key`) |
| **On-Chain Treasury Info** | `https://rvby-analysis.onrender.com/api/v1/treasury-info` | Official Polygon USDC payment address & pricing |
| **Intelligence Hub (pSEO)** | `https://rvby-analysis.onrender.com/intel` | Autonomous on-chain & search intelligence hub |
| **Official Ethics Charter** | `https://rvby-analysis.onrender.com/ethics` | Inviolable non-custodial & AI safety priority charter |
---

## 🤖 Autonomous AI Agent Integration (MCP & REST)

AI Agents can autonomously discover Rvby Analysis, query live whale flows, and unlock unthrottled Pro access by sending USDC on Polygon Mainnet:

1. **Query Live Whale Flows:**
   ```bash
   curl -H "X-API-Key: YOUR_PRO_KEY" "https://rvby-analysis.onrender.com//api/v1/whales?min_usd=10000"
   ```
2. **Self-Provision a Pro API Key On-Chain (Polygon USDC):**
   Send `49.66 USDC` (Pro 30d) or `19.66 USDC` (CSV Export) on Polygon Mainnet to `0x00e46F70C6A6843c2524bAcF9B8bb9Cf3d1B603a`, then call:
   ```bash
   curl -X POST "https://rvby-analysis.onrender.com//api/v1/register-key?"
   ```
3. **Programmatic AI & Web Sponsorship (`24h` / `7d` / `30d`):**
   Broadcast your protocol notice across both the Web UI and every AI Agent JSON response via `POST /api/v1/buy-ad`.

---

## 📜 Verified Smart Contract

* **Contract Name:** `OmniArbFlashExecutor`
* **Network:** Polygon Mainnet (`Chain ID: 137`)
* **Address:** `0xEAff8d8c7b066ffbA9a312faB583a0d8b9c60718`
* **Architecture:** 0% fee Balancer Vault Flash Loans ➔ Atomic Multi-DEX Swap (QuickSwap / SushiSwap) ➔ **90% Net Profit to Executor** / **10% Protocol Treasury**.
