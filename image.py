<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>TradeVision AI</title>

<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #0d1117;
    color: white;
    text-align: center;
}

header {
    padding: 60px 20px;
}

.logo img {
    max-width: 280px;
    margin-bottom: 25px;
}

h1 {
    font-size: 28px;
    margin-bottom: 15px;
}

.descricao {
    max-width: 750px;
    margin: 0 auto 30px auto;
    font-size: 18px;
    line-height: 1.6;
    color: #c9d1d9;
}

button {
    padding: 14px 28px;
    border: none;
    border-radius: 10px;
    background: #00ffcc;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    margin: 10px;
}

.section {
    display: none;
    margin-top: 40px;
}

.planos {
    display: flex;
    justify-content: center;
    gap: 30px;
    flex-wrap: wrap;
}

.plano {
    background: #161b22;
    padding: 25px;
    border-radius: 15px;
    width: 260px;
}

.preco {
    font-size: 26px;
    font-weight: bold;
    margin: 15px 0;
}

input {
    padding: 10px;
    border-radius: 8px;
    border: none;
    width: 250px;
    margin-top: 15px;
}

#resultado {
    margin-top: 20px;
    white-space: pre-wrap;
    background: #161b22;
    padding: 20px;
    border-radius: 10px;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
}
</style>
</head>

<body>

<header>

    <div class="logo">
        <img src="logo.png" alt="TradeVision AI">
    </div>

    <h1>Inteligência Artificial para Análise de Mercado</h1>

    <div class="descricao">
        O TradeVision AI utiliza Inteligência Artificial para analisar gráficos financeiros,
        identificar tendências e estimar o tempo provável de movimentação.
        <br><br>
        Tecnologia avançada para traders que querem decisões mais estratégicas.
    </div>

    <button id="btnPlanos" onclick="mostrarPlanos()">Ver Planos</button>

</header>

<!-- PLANOS -->
<div class="section" id="planos">

    <h2>Escolha seu Plano</h2>

    <div class="planos">

        <div class="plano">
            <h3>Teste Gratuito</h3>
            <div class="preco">2 usos grátis</div>
            <p>Acesso limitado à IA</p>
            <button onclick="ativarTeste()">Usar Teste</button>
        </div>

        <div class="plano">
            <h3>Plano Starter</h3>
            <div class="preco">R$29</div>
            <p>Análises ilimitadas</p>
            <button>Assinar</button>
        </div>

        <div class="plano">
            <h3>Plano Pro</h3>
            <div class="preco">R$60</div>
            <p>Análises avançadas + prioridade</p>
            <button>Assinar</button>
        </div>

    </div>

</div>

<!-- IA -->
<div class="section" id="ia">

    <h2>Envie seu print</h2>

    <input type="file" id="imagem" accept="image/*">
    <br>
    <button onclick="analisar()">Analisar com IA</button>

    <div id="resultado"></div>

</div>

<script>

let usosRestantes = 2;

function mostrarPlanos() {
    document.getElementById("btnPlanos").style.display = "none"; // some botão inicial
    document.getElementById("planos").style.display = "block";
}

function ativarTeste() {
    document.getElementById("planos").style.display = "none"; // some planos
    document.getElementById("ia").style.display = "block"; // aparece IA
}

function analisar() {

    if (usosRestantes <= 0) {
        alert("Você atingiu o limite do teste gratuito.");
        return;
    }

    const fileInput = document.getElementById('imagem');
    const resultado = document.getElementById('resultado');

    if (!fileInput.files.length) {
        alert("Envie uma imagem primeiro!");
        return;
    }

    usosRestantes--;

    resultado.innerText = "Analisando com IA...\n\n";

    setTimeout(() => {
        resultado.innerText += 
        "Tendência identificada: Alta\n" +
        "Zona de suporte próxima\n" +
        "Sugestão: Aguardar confirmação\n" +
        "Tempo estimado: 1 a 3 horas\n\n" +
        "Usos restantes: " + usosRestantes;
    }, 2000);
}

</script>

</body>
</html>
