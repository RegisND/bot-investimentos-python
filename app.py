import pandas as pd # type: ignore
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from datetime import datetime
import time
import os

# --- CONFIGURAÇÃO ---
CARTEIRA = [
    {"codigo": "VGRI11", "tipo": "fiis"},
    {"codigo": "PETR4",  "tipo": "acoes"},
    {"codigo": "MXRF11", "tipo": "fiis"},
    {"codigo": "WEGE3",  "tipo": "acoes"},
    {"codigo": "BBAS3",  "tipo": "acoes"},
    {"codigo": "HGLG11", "tipo": "fiis"}
]

options = Options()
# Substituímos o --start-maximized pelo --kiosk (Tela Cheia Real)
options.add_argument("--kiosk") 
options.add_argument("--log-level=3") 
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36")

# Remove avisos de "O Chrome está sendo controlado..." para o vídeo ficar limpo
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

navegador = webdriver.Chrome(options=options)

print("🚀 Iniciando Bot Investidor10 (Modo Tela Cheia)...")
dados_finais = []

try:
    for ativo in CARTEIRA:
        codigo = ativo['codigo']
        categoria = ativo['tipo']
        
        print("--------------------------------")
        print(f"🔍 Acessando: {codigo}...", end=" ")
        
        url = f"https://investidor10.com.br/{categoria}/{codigo.lower()}/"
        navegador.get(url)
        time.sleep(3) # Tempo para o site carregar e o vídeo capturar
        
        # 1. Leitura em Bloco (P/VP, DY, Valorização)
        try:
            try:
                container = navegador.find_element(By.ID, "cards-ticker")
            except:  # noqa: E722
                container = navegador.find_element(By.CLASS_NAME, "grid-ticker")
                
            texto_bruto = container.text
            linhas = texto_bruto.split('\n')
            
            dados = {"Cotação": "-", "P/VP": "-", "DY": "-", "Val. 12M": "-"}
            
            for i, linha in enumerate(linhas):
                if "P/VP" in linha and i+1 < len(linhas):
                    dados["P/VP"] = linhas[i+1]
                elif "DY" in linha and i+1 < len(linhas):
                    dados["DY"] = linhas[i+1]
                elif "Valorização" in linha and i+1 < len(linhas):
                    dados["Val. 12M"] = linhas[i+1]
        except:  # noqa: E722
            pass # Se falhar o bloco, tenta pegar o preço abaixo

        # 2. Busca "Sniper" para o Preço (Cotação)
        try:
            elementos_valor = navegador.find_elements(By.CLASS_NAME, "_card-body")
            for elem in elementos_valor:
                texto = elem.text
                if "R$" in texto and len(texto) < 25:
                     dados["Cotação"] = texto.replace("Cotação", "").replace("R$", "").strip()
                     break
        except:  # noqa: E722
            pass

        print(f"✅ R$ {dados['Cotação']} | P/VP: {dados['P/VP']}")

        dados_finais.append({
            "Data": datetime.now().strftime("%d/%m/%Y"),
            "Ativo": codigo,
            "Tipo": categoria.upper(),
            "Cotação": dados["Cotação"],
            "P/VP": dados["P/VP"],
            "DY (12M)": dados["DY"],
            "Valorização": dados["Val. 12M"]
        })

except Exception as e:
    print(f"❌ Erro fatal: {e}")

finally:
    # Garante que o navegador feche mesmo se der erro
    navegador.quit()

# 3. EXCEL
if dados_finais:
    print("\n💾 Gerando Excel...")
    nome_arquivo = "Relatorio_Investimentos.xlsx"
    try:
        # Se arquivo existe, anexa. Se não, cria.
        if os.path.exists(nome_arquivo):
            try:
                df_novo = pd.read_excel(nome_arquivo)
                df_coletado = pd.DataFrame(dados_finais)
                pd.concat([df_novo, df_coletado], ignore_index=True).to_excel(nome_arquivo, index=False)
            except:  # noqa: E722
                 # Backup se o arquivo estiver corrompido
                 pd.DataFrame(dados_finais).to_excel(nome_arquivo, index=False)
        else:
             pd.DataFrame(dados_finais).to_excel(nome_arquivo, index=False)
        
        print("🏆 SUCESSO! Abrindo planilha...")
        os.startfile(nome_arquivo)
    except PermissionError:
        print("❌ Feche o Excel aberto!")