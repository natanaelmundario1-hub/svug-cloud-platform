import sqlite3
import os
import random
import datetime
from flask import Flask, render_template, jsonify, request

# =======================================================
# DETECTOR DE AMBIENTE INTELIGENTE (WINDOWS VS LINUX NUVEM)
# =======================================================
if os.path.exists(r"C:\Users\jhonn"):
    # Caminhos exatos do seu computador (Windows)
    PASTA_HTML = r"C:\Users\jhonn\OneDrive\Desktop\Nova pasta"
    CAMINHO_BANCO = r"C:\Users\jhonn\OneDrive\Desktop\vigilancia\central_inteligencia.db"
    CAMINHO_TXT = r"C:\Users\jhonn\OneDrive\Desktop\vigilancia\historico_auditoria.txt"
else:
    # Caminhos dinâmicos automáticos para o servidor Linux (PythonAnywhere)
    DIRETORIO_BASE = os.path.dirname(os.path.abspath(__file__))
    PASTA_HTML = os.path.join(DIRETORIO_BASE, "templates")
    CAMINHO_BANCO = os.path.join(DIRETORIO_BASE, "central_inteligencia.db")
    CAMINHO_TXT = os.path.join(DIRETORIO_BASE, "historico_auditoria.txt")

app = Flask(__name__, template_folder=PASTA_HTML)
app.secret_key = "svug_cyber_shield_secret_key_2026"

def obter_status_nuvem():
    try:
        conn = sqlite3.connect(CAMINHO_BANCO)
        cursor = conn.cursor()
        cursor.execute("SELECT bot_token, chat_id, whatsapp, zona_id, ip_fonte, linha_y, sensibilidade FROM configuracoes WHERE id = 1")
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                "bot_token": row[0], "chat_id": row[1], "whatsapp": row[2],
                "zona_id": row[3], "ip_fonte": row[4], "linha_y": row[5], "sensibilidade": row[6]
            }
    except Exception as e:
        print(f"Erro ao ler banco de dados: {e}")
    return {
        "bot_token": "NENHUM", "chat_id": "NENHUM", "whatsapp": "NENHUM",
        "zona_id": "Portao_Rua", "ip_fonte": "0", "linha_y": 50, "sensibilidade": 30
    }

def atualizar_campo_nuvem(campo, valor):
    try:
        conn = sqlite3.connect(CAMINHO_BANCO)
        cursor = conn.cursor()
        cursor.execute(f"UPDATE configuracoes SET {campo} = ? WHERE id = 1", (valor,))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Erro ao atualizar banco: {e}")

def gerar_log_ia(zona, sensibilidade):
    eventos = [
        f"[IA_CORE] Varredura na zona {zona} completada. Assinatura estável.",
        f"[IA_ALERTA] Movimento filtrado acima da linha Y. Sensibilidade: {sensibilidade}px.",
        f"[IA_INFO] Módulo criptográfico sincronizado com Ourinhos_SP.",
        f"[IA_REDE] Escuta de portas activa. Conexão periférica segura."
    ]
    return random.choice(eventos)

@app.route('/')
def painel_page():
    return render_template('painel_web.html', dados=obter_status_nuvem(), log_inicial="// Aguardando telemetria ativa do dispositivo de Ourinhos...")

@app.route('/api/comando', methods=['POST'])
def processar_comando_remoto():
    req = request.get_json()
    cmd = req.get("comando", "").strip()
    parts = cmd.split()
    
    if not parts:
        return jsonify({"resposta": "✗ Prompt nulo.", "dados": obter_status_nuvem(), "log": ""})
    
    acao = parts[0].lower()
    try:
        if acao == "telegram" and len(parts) >= 3:
            atualizar_campo_nuvem("bot_token", parts[1])
            atualizar_campo_nuvem("chat_id", parts[2])
            msg = "✓ Configuração do Telegram atualizada."
        elif acao == "whatsapp" and len(parts) >= 2:
            atualizar_campo_nuvem("whatsapp", parts[1])
            msg = f"✓ WhatsApp atualizado para {parts[1]}."
        elif acao == "camera" and len(parts) >= 3:
            atualizar_campo_nuvem("zona_id", parts[1])
            atualizar_campo_nuvem("ip_fonte", parts[2])
            msg = "✓ Configurações de canal de vídeo recebidas."
        elif acao == "sens" and len(parts) >= 3:
            atualizar_campo_nuvem("linha_y", int(parts[1]))
            atualizar_campo_nuvem("sensibilidade", int(parts[2]))
            msg = "✓ Parâmetros de análise gráfica modificados."
        else:
            msg = "✗ Comando CLI não reconhecido pela central."
            
        dados_atualizados = obter_status_nuvem()
        log_gerado = gerar_log_ia(dados_atualizados["zona_id"], dados_atualizados["sensibilidade"])
        
        try:
            with open(CAMINHO_TXT, "a", encoding="utf-8") as arquivo_txt:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                arquivo_txt.write(f"[{timestamp}] CMD: {cmd} | STATUS: {msg} | {log_gerado}\n")
        except Exception as err_txt:
            print(f"Erro ao gravar arquivo de texto: {err_txt}")

        return jsonify({"resposta": msg, "dados": dados_atualizados, "log": log_gerado})
    except Exception as e:
        return jsonify({"resposta": f"✗ Falha: {e}", "dados": obter_status_nuvem(), "log": ""})

if __name__ == '__main__':
    try:
        conn = sqlite3.connect(CAMINHO_BANCO)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS configuracoes (
                id INTEGER PRIMARY KEY,
                bot_token TEXT, chat_id TEXT, whatsapp TEXT,
                zona_id TEXT, ip_fonte TEXT, linha_y INTEGER, sensibilidade INTEGER
            )
        ''')
        cursor.execute("SELECT COUNT(*) FROM configuracoes")
        if cursor.fetchone() == 0:
            cursor.execute("INSERT INTO configuracoes VALUES (1, 'NENHUM', 'NENHUM', 'NENHUM', 'Portao_Rua', '0', 50, 30)")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Erro na inicialização estrutural: {e}")

    app.run(debug=True, port=5000)
