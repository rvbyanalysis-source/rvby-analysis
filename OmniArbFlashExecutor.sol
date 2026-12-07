// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IERC20 {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
}

interface IBalancerVault {
    function flashLoan(
        address recipient,
        address[] memory tokens,
        uint256[] memory amounts,
        bytes memory userData
    ) external;
}

interface IUniswapV2Router {
    function swapExactTokensForTokens(
        uint amountIn,
        uint amountOutMin,
        address[] calldata path,
        address to,
        uint deadline
    ) external returns (uint[] memory amounts);
}

/**
 * @title OmniArbFlashExecutor
 * @notice Moteur d'arbitrage atomique sans capital (Flash Loan) compatible Humains & Agents IA.
 * @dev Utilise Balancer V2 (0% frais) et supporte n'importe quel actif (Carbone, DeFi, RWA).
 */
contract OmniArbFlashExecutor {
    address public owner;
    address public immutable balancerVault;
    uint256 public platformFeeBps = 1000; // 1000 BPS = 10% de commission sur les profits
    uint256 public constant MAX_FEE_BPS = 3000; // Plafond de sécurité à 30% max

    struct ArbParams {
        address routerBuy;      // DEX où l'actif est sous-évalué (ex: QuickSwap)
        address routerSell;     // DEX où l'actif est surévalué (ex: SushiSwap)
        address tokenBorrow;    // Token emprunté (ex: USDC ou WMATIC)
        address tokenTarget;    // Token ciblé (ex: BCT, NCT, KLIMA ou autre)
        uint256 minProfit;      // Profit minimum exigé par l'appelant pour valider le trade
        address beneficiary;    // Adresse de l'humain ou du Smart Wallet de l'Agent IA
    }

    event ArbitrageExecuted(
        address indexed executor,
        address indexed tokenBorrowed,
        address indexed tokenTarget,
        uint256 netProfit,
        uint256 platformFee
    );

    modifier onlyOwner() {
        require(msg.sender == owner, "Non autorise");
        _;
    }

    // Sur Polygon & Base, l'adresse du Balancer Vault est : 0xBA12222222228d8Ba445958a75a0704d566BF2C8
    constructor(address _balancerVault) {
        owner = msg.sender;
        balancerVault = _balancerVault;
    }

    /**
     * @notice Point d'entrée unique pour les Humains (via dApp) et les Agents IA (via API/MCP).
     */
    function executeArbitrage(
        uint256 _loanAmount,
        ArbParams calldata _params
    ) external {
        address[] memory tokens = new address[](1);
        tokens[0] = _params.tokenBorrow;

        uint256[] memory amounts = new uint256[](1);
        amounts[0] = _loanAmount;

        bytes memory userData = abi.encode(_params);

        // Déclenche le Flash Loan (appelle automatiquement receiveFlashLoan ci-dessous)
        IBalancerVault(balancerVault).flashLoan(address(this), tokens, amounts, userData);
    }

    /**
     * @notice Callback exécuté atomiquement par Balancer pendant le prêt.
     */
    function receiveFlashLoan(
        address[] memory tokens,
        uint256[] memory amounts,
        uint256[] memory feeAmounts,
        bytes memory userData
    ) external {
        require(msg.sender == balancerVault, "Appelant invalide");

        ArbParams memory params = abi.decode(userData, (ArbParams));
        uint256 loanAmount = amounts[0];
        uint256 totalDebt = loanAmount + feeAmounts[0];

        // 1. Achat de l'actif cible (ex: Crédit Carbone) sur le DEX A
        IERC20(params.tokenBorrow).approve(params.routerBuy, loanAmount);
        
        address[] memory buyPath = new address[](2);
        buyPath[0] = params.tokenBorrow;
        buyPath[1] = params.tokenTarget;

        uint[] memory boughtAmounts = IUniswapV2Router(params.routerBuy).swapExactTokensForTokens(
            loanAmount,
            1, // Le contrôle du slippage final se fait sur le profit net à la fin
            buyPath,
            address(this),
            block.timestamp
        );

        uint256 targetAcquired = boughtAmounts[1];

        // 2. Revente immédiate de l'actif cible sur le DEX B
        IERC20(params.tokenTarget).approve(params.routerSell, targetAcquired);

        address[] memory sellPath = new address[](2);
        sellPath[0] = params.tokenTarget;
        sellPath[1] = params.tokenBorrow;

        uint[] memory soldAmounts = IUniswapV2Router(params.routerSell).swapExactTokensForTokens(
            targetAcquired,
            1,
            sellPath,
            address(this),
            block.timestamp
        );

        uint256 finalBalance = soldAmounts[1];

        // 3. Vérification stricte de la rentabilité (Garantie anti-perte)
        require(finalBalance > totalDebt, "Arbitrage non rentable : annulation");
        uint256 grossProfit = finalBalance - totalDebt;
        require(grossProfit >= params.minProfit, "Profit inferieur au seuil exige");

        // 4. Remboursement du Flash Loan à Balancer
        IERC20(params.tokenBorrow).transfer(balancerVault, totalDebt);

        // 5. Répartition des gains (Plateforme vs Utilisateur/Agent IA)
        uint256 fee = (grossProfit * platformFeeBps) / 10000;
        uint256 userNetProfit = grossProfit - fee;

        if (fee > 0) {
            IERC20(params.tokenBorrow).transfer(owner, fee);
        }
        if (userNetProfit > 0) {
            IERC20(params.tokenBorrow).transfer(params.beneficiary, userNetProfit);
        }

        emit ArbitrageExecuted(
            params.beneficiary,
            params.tokenBorrow,
            params.tokenTarget,
            userNetProfit,
            fee
        );
    }

    // --- Fonctions d'administration (pour la gestion et la revente en marque blanche) ---

    function setPlatformFee(uint256 _newFeeBps) external onlyOwner {
        require(_newFeeBps <= MAX_FEE_BPS, "Commission trop elevee");
        platformFeeBps = _newFeeBps;
    }

    function transferOwnership(address _newOwner) external onlyOwner {
        require(_newOwner != address(0), "Adresse invalide");
        owner = _newOwner;
    }

    // Récupération de fonds bloqués par erreur
    function rescueTokens(address _token) external onlyOwner {
        uint256 bal = IERC20(_token).balanceOf(address(this));
        IERC20(_token).transfer(owner, bal);
    }
}
