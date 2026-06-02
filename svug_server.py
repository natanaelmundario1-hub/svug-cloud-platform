<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚡ S.V.U.G CLOUD // LOGIN ACCES</title>
    <style>
        body {
            background-color: #050811;
            color: #ffffff;
            font-family: 'Courier New', Courier, monospace;
            margin: 0;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .login-box {
            background-color: #101726;
            border: 1px solid #00a8ff;
            padding: 40px;
            width: 350px;
            box-shadow: 0 0 25px rgba(0, 168, 255, 0.3);
            text-align: center;
            position: relative;
        }
        .login-box::before {
            content: "■ SECURITY_CORE_V14.0";
            position: absolute;
            top: -22px;
            left: 0;
            color: #00ffcc;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 1px;
        }
        h2 {
            color: #00ffcc;
            margin-bottom: 30px;
            text-shadow: 0 0 10px rgba(0, 255, 204, 0.4);
            font-size: 18px;
        }
        .input-group {
            margin-bottom: 20px;
            text-align: left;
        }
        .input-group label {
            display: block;
            color: #89b4fa;
            font-size: 11px;
            margin-bottom: 6px;
        }
        .input-group input {
            width: 100%;
            padding: 10px;
            background-color: #050811;
            border: 1px solid #445577;
            color: #00ffcc;
            font-family: 'Courier New';
            font-size: 13px;
            box-sizing: border-box;
        }
        .input-group input:focus {
            outline: none;
            border-color: #00ffcc;
            box-shadow: 0 0 8px rgba(0, 255, 204, 0.3);
        }
        .btn-access {
            width: 100%;
            padding: 12px;
            background-color: #00ffcc;
            color: #050811;
            border: none;
            font-family: 'Courier New';
            font-weight: bold;
            font-size: 13px;
            cursor: pointer; /* Correção técnica aqui */
            margin-top: 15px;
            box-shadow: 0 0 10px rgba(0, 255, 204, 0.2);
            transition: all 0.3s ease;
        }
        .btn-access:hover {
            background-color: #33ffdd;
            box-shadow: 0 0 15px rgba(0, 255, 204, 0.4);
        }
        .hud-footer {
            margin-top: 25px;
            color: #445577;
            font-size: 10px;
            letter-spacing: 1px;
        }
        .error-msg {
            color: #ff5555;
            font-size: 11px;
            margin-top: 10px;
            display: none;
            text-shadow: 0 0 5px rgba(255, 85, 85, 0.4);
        }
    </style>
</head>
<body>

    <div class="login-box">
        <h2>// AEGIS_CLOUD_LOGIN</h2>
        
        <form id="loginForm">
            <div class="input-group">
                <label>OPERADOR / USUÁRIO:</label>
                <input type="text" id="usuario" placeholder="ex: jhonny_admin" required autocomplete="off">
            </div>
            
            <div class="input-group">
                <label>CHAVE DE ACESSO (SENHA):</label>
                <input type="password" id="senha" placeholder="••••••••••••" required>
            </div>
            
            <button type="submit" id="btnSubmit" class="btn-access">[ ENTRAR NA CENTRAL ]</button>
            <div id="errorBox" class="error-msg">✗ CREDENCIAIS INVÁLIDAS NO SECURITY_CORE</div>
        </form>

        <div class="hud-footer">
            // STATUS: ESCUTA_DE_PORTA_ATIVA<br>
            // LOCAL: OURINHOS_SP
        </div>
    </div>

    <script>
        document.getElementById('loginForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const btn = document.getElementById('btnSubmit');
            const errorBox = document.getElementById('errorBox');
            const user = document.getElementById('usuario').value;
            const pass = document.getElementById('senha').value;
            
            // Efeito visual de carregamento cyberpunk
            btn.innerText = "[ AUTENTICANDO CRIPTOGRAFIA... ]";
            btn.style.backgroundColor = "#ffaa00";
            errorBox.style.display = "none";
            
            try {
                // Envia os dados para a API de autenticação do seu svug_server.py
                const response = await fetch('/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ usuario: user, senha: pass })
                });
                
                const resultado = await response.json();
                
                if (resultado.autenticado) {
                    // Se a senha estiver correta, redireciona o admin para o painel de monitoramento
                    window.location.href = resultado.redirecionar;
                } else {
                    // Se falhar, exibe a falha sem dar refresh na página
                    btn.innerText = "[ ENTRAR NA CENTRAL ]";
                    btn.style.backgroundColor = "#00ffcc";
                    errorBox.innerText = `✗ ${resultado.mensagem}`;
                    errorBox.style.display = "block";
                }
            } catch (err) {
                btn.innerText = "[ ENTRAR NA CENTRAL ]";
                btn.style.backgroundColor = "#00ffcc";
                errorBox.innerText = "✗ ERRO DE CONEXÃO COM O SVUG_SERVER";
                errorBox.style.display = "block";
            }
        });
    </script>
</body>
</html>
