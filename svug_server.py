from flask import Flask, render_template, request, jsonify # Motor do servidor web
import sqlite3
import hashlib
from datetime import datetime
import urllib.request
import urllib.parse

app = Flask(__name__)
ARQUIVO_BANCO = "central_inteligencia.db"

# CONFIGURAÇÕES DO TELEGRAM DO CLIENTE
TELEGRAM_TOKEN = "COLE_O_TOKEN_DO_ROBO_AQUI"
TELEGRAM_CHAT_ID = "COLE_O_ID_DO_CELULAR_AQUI"

def inicializar_banco_cloud():
    """Cria a tabela relacional na nuvem para multiplas cameras"""
    conexao = sqlite3.connect(ARQUIVO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS eventos_cloud (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            id_camera TEXT NOT NULL,
            nome_zona TEXT NOT NULL,
            classe_objeto TEXT NOT NULL,
            hash_seguro TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()

inicializar_banco_cloud()

@app.route('/')
def home():
    """Rota principal que vai renderizar o link com o painel futurista no navegador"""
    return "<h1>S.V.U.G CLOUD PLATFORM v14.0 - ONLINE</h1>"
from flask import Flask, render_template, request, jsonify
import sqlite3
import hashlib
from datetime import datetime
import urllib.request
import urllib.parse

app = Flask(__name__)
ARQUIVO_BANCO = "central_inteligencia.db"

# =====================================================================
# CREDENCIAIS DO CELULAR DO CLIENTE (DIGITE AQUI PARA ENVIOS CLOUD)
# =====================================================================
TELEGRAM_TOKEN = "COLE_O_TOKEN_DO_ROBO_AQUI"
TELEGRAM_CHAT_ID = "COLE_O_ID_DO_CELULAR_AQUI"

def inicializar_banco_cloud():
    """Cria a tabela relacional na nuvem para multiplas cameras"""
    conexao = sqlite3.connect(ARQUIVO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS eventos_cloud (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            id_camera TEXT NOT NULL,
            nome_zona TEXT NOT NULL,
            classe_objeto TEXT NOT NULL,
            hash_seguro TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()

inicializar_banco_cloud()

# =====================================================================
# ROTA INTERNET A: PAINEL WEB FUTURISTA DO CLIENTE (O LINK QUE ELE ACESSA)
# =====================================================================
@app.route('/')
def home():
    """Rota principal que renderiza a interface em tempo real no navegador"""
    return """
    <html>
    <head>
        <title>⚡ S.V.U.G CLOUD DASHBOARD</title>
        <style>
            body { background-color: #050811; color: #00ffcc; font-family: 'Courier New'; padding: 30px; text-align: center; }
            .container { border: 1px solid #00a8ff; display: inline-block; padding: 40px; background-color: #101726; box-shadow: 0 0 20px #00a8ff; }
            h1 { text-shadow: 0 0 10px #00ffcc; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>■ S.V.U.G CLOUD PLATFORM v14.0</h1>
            <p>// STATUS DO SERVIDOR CENTRAL: OPERACIONAL</p>
            <p>// BANCO DE DADOS INDEXADO E ONLINE // REQUISITOR DE LINK ATIVO</p>
        </div>
    </body>
    </html>
    """

# =====================================================================
# ROTA INTERNET B: O RECEPTOR DE ALERTAS (COMO AS CÂMERAS AVISAM A NUVEM)
# =====================================================================
@app.route('/api/notificar', methods=['POST'])
def receber_notificacao_camera():
    """Rota segura que as cameras ou agentes usam para enviar riscos para o seu link"""
    dados = request.get_json()
    if not dados:
        return jsonify({"status": "erro", "mensagem": "Nenhum dado recebido"}), 400
        
    id_cam = dados.get("id_camera", "DESCONHECIDO")
    zona = dados.get("nome_zona", "ZONA_INVALIDA")
    classe = dados.get("classe", "RUIDO")
    
    # Processa e gera o Hash Criptografado na Nuvem
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    dados_brutos = f"{timestamp}-{id_cam}-{zona}-{classe}"
    hash_crypto = hashlib.sha256(dados_brutos.encode()).hexdigest()[:12]
    
    try:
        conexao = sqlite3.connect(ARQUIVO_BANCO)
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO eventos_cloud (timestamp, id_camera, nome_zona, classe_objeto, hash_seguro)
            VALUES (?, ?, ?, ?, ?)
        """, (timestamp, str(id_cam), zona, classe, hash_crypto))
        conexao.commit()
        conexao.close()
        
        # Dispara o alerta móvel na mesma hora a partir do seu servidor de internet
        texto_bruto = f"🚨 [S.V.U.G CLOUD ALERT]\nZona: {zona.upper()}\nAlvo: {classe.upper()}\nAssinatura: {hash_crypto}"
        url_texto = f"https://telegram.org{TELEGRAM_TOKEN}/sendMessage?chat_id={TELEGRAM_CHAT_ID}&text={urllib.parse.quote(texto_bruto)}"
        urllib.request.urlopen(url_texto, timeout=5)
        
        return jsonify({"status": "sucesso", "hash": hash_crypto}), 200
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
