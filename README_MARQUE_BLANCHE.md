# ⚡ Rvby Analysis PROTOCOL — Kit Marque Blanche (Arbitrage Flash Loan & Whale Radar)

## Présentation
Rvby Analysis est une infrastructure DeFi clé en main permettant :
1. **D'exécuter des arbitrages Multi-DEX sans capital** via des Flash Loans atomiques (0 % de frais d'emprunt via Balancer, partage automatique 90 % utilisateur / 10 % opérateur).
2. **De détecter en temps réel les flux Smart Money (1k–10k $), Baleines (10k–50k $) et Méga-Baleines (> 50k $)** et de monétiser ce flux auprès de robots de trading et d'Agents IA via clé API (`X-API-Key`) et protocole MCP (`/.well-known/mcp.json`).

## Installation Rapide (3 minutes)
1. Installer Python 3.10+ et exécuter : `pip install -r requirements.txt`
2. Déployer `Rvby AnalysisFlashExecutor.sol` sur le réseau EVM de votre choix (Polygon, Base, Arbitrum) et renseigner son adresse dans `EXECUTOR_CONTRACT`.
3. Renseigner votre adresse de réception des revenus dans `TREASURY_WALLET`.
4. Lancer le moteur : `python -m uvicorn arb_engine_api:app --host 0.0.0.0 --port 8000`
5. Accéder au terminal : `http://localhost:8000/app`
