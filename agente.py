"""
Agente Organizador de Arquivos com IA
======================================
Desafio do curso DIO.IO

O QUE É UM AGENTE DE IA?
-------------------------
Diferente de um script comum (que segue passos fixos), um AGENTE
de IA segue um ciclo de decisão autônoma:

    ┌──────────┐
    │ OBSERVAR │ ◀─── lê o ambiente (arquivos da pasta)
    └────┬─────┘
         ▼
    ┌──────────┐
    │  PENSAR  │ ◀─── usa IA pra decidir o que fazer
    └────┬─────┘
         ▼
    ┌──────────┐
    │   AGIR   │ ◀─── executa a ação no mundo real (move arquivo)
    └────┬─────┘
         │
         └──── repete pro próximo arquivo

Este código implementa esse ciclo de forma explícita.
"""

import os
import shutil
import json
from pathlib import Path
from datetime import datetime
from anthropic import Anthropic

from prompts import montar_prompt_classificacao

# Tenta carregar variáveis do arquivo .env (se existir)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # Se python-dotenv não tiver instalado, continua normal
    # (vai usar a variável de ambiente do sistema)
    pass


# ============================================================
# CONFIGURAÇÕES DO AGENTE
# ============================================================

PASTA_ENTRADA = "./entrada"
PASTA_SAIDA = "./organizado"

# As "ações" que o agente sabe executar (pastas válidas)
CATEGORIAS = [
    "documentos_fiscais",
    "trabalho",
    "estudos",
    "pessoal",
    "codigo",
    "midia",
    "outros"
]

# Modelo de IA usado pelo "cérebro" do agente
MODELO_IA = "claude-sonnet-4-5"

# Cliente da API (lê a chave da variável de ambiente ANTHROPIC_API_KEY)
client = Anthropic()


# ============================================================
# ETAPA 1: OBSERVAR — o agente percebe o ambiente
# ============================================================

def observar_ambiente() -> list:
    """
    O agente "olha" pra pasta de entrada e descobre quais
    arquivos existem pra processar.
    """
    pasta = Path(PASTA_ENTRADA)

    if not pasta.exists():
        pasta.mkdir(parents=True)
        print(f"📁 Pasta '{PASTA_ENTRADA}' criada. Coloque arquivos lá!")
        return []

    arquivos = [f for f in pasta.iterdir() if f.is_file()]
    return arquivos


def ler_amostra_arquivo(caminho: Path) -> str:
    """
    Lê uma amostra do conteúdo do arquivo. Para texto, pega
    os primeiros 2000 caracteres. Para binários (imagem, vídeo),
    descreve o arquivo pelos metadados.
    """
    extensoes_texto = {'.txt', '.md', '.csv', '.json', '.py',
                       '.js', '.html', '.css', '.log', '.xml'}

    if caminho.suffix.lower() in extensoes_texto:
        try:
            with open(caminho, 'r', encoding='utf-8', errors='ignore') as f:
                conteudo = f.read(2000)
            return f"NOME: {caminho.name}\nCONTEÚDO:\n{conteudo}"
        except Exception as e:
            return f"NOME: {caminho.name} (erro ao ler: {e})"
    else:
        tamanho_kb = caminho.stat().st_size / 1024
        return (f"NOME: {caminho.name}\n"
                f"EXTENSÃO: {caminho.suffix}\n"
                f"TAMANHO: {tamanho_kb:.1f} KB\n"
                f"(arquivo binário — decida pela extensão e nome)")


# ============================================================
# ETAPA 2: PENSAR — o agente decide o que fazer (usando IA)
# ============================================================

def pensar(info_arquivo: str) -> dict:
    """
    O "cérebro" do agente: manda a observação pra IA e recebe
    de volta uma decisão estruturada (categoria + confiança + motivo).
    """
    prompt = montar_prompt_classificacao(info_arquivo, CATEGORIAS)

    resposta = client.messages.create(
        model=MODELO_IA,
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    texto = resposta.content[0].text.strip()

    # Limpa caso a IA tenha envolvido o JSON em ```
    if texto.startswith("```"):
        linhas = texto.split("\n")
        texto = "\n".join(linhas[1:-1])

    decisao = json.loads(texto)

    # Validação: se a IA inventou uma categoria, força "outros"
    if decisao["categoria"] not in CATEGORIAS:
        decisao["categoria"] = "outros"
        decisao["motivo"] = f"[corrigido] {decisao.get('motivo', '')}"

    return decisao


# ============================================================
# ETAPA 3: AGIR — o agente executa a ação no mundo real
# ============================================================

def agir(arquivo: Path, categoria: str) -> Path:
    """
    Executa a ação decidida pelo agente: cria a pasta da
    categoria (se não existir) e move o arquivo pra lá.
    """
    pasta_destino = Path(PASTA_SAIDA) / categoria
    pasta_destino.mkdir(parents=True, exist_ok=True)

    destino = pasta_destino / arquivo.name

    # Evita sobrescrever arquivos com mesmo nome
    contador = 1
    while destino.exists():
        novo_nome = f"{arquivo.stem}_{contador}{arquivo.suffix}"
        destino = pasta_destino / novo_nome
        contador += 1

    shutil.move(str(arquivo), str(destino))
    return destino


# ============================================================
# CICLO DO AGENTE: junta OBSERVAR → PENSAR → AGIR
# ============================================================

def executar_agente():
    """
    Loop principal do agente. Para cada arquivo encontrado,
    executa o ciclo completo de decisão.
    """
    print("=" * 60)
    print("🤖 AGENTE ORGANIZADOR INICIADO")
    print(f"   Modelo de IA: {MODELO_IA}")
    print(f"   Início: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 60 + "\n")

    # ── OBSERVAR ──
    arquivos = observar_ambiente()

    if not arquivos:
        print("📂 Nenhum arquivo pra processar.")
        return

    print(f"👀 Observado: {len(arquivos)} arquivo(s) na pasta.\n")

    # Histórico de decisões (memória do agente)
    memoria = []

    for i, arquivo in enumerate(arquivos, start=1):
        print(f"━━━ [{i}/{len(arquivos)}] {arquivo.name} ━━━")

        try:
            # ── OBSERVAR (detalhe) ──
            print("  👀 Observando conteúdo...")
            info = ler_amostra_arquivo(arquivo)

            # ── PENSAR ──
            print("  🧠 Pensando (consultando IA)...")
            decisao = pensar(info)
            print(f"     → categoria: {decisao['categoria']}")
            print(f"     → confiança: {decisao.get('confianca', '?')}")
            print(f"     → motivo: {decisao['motivo']}")

            # ── AGIR ──
            print("  ✋ Agindo (movendo arquivo)...")
            destino = agir(arquivo, decisao["categoria"])
            print(f"     ✅ {destino}\n")

            memoria.append({
                "arquivo": arquivo.name,
                "categoria": decisao["categoria"],
                "confianca": decisao.get("confianca"),
                "motivo": decisao["motivo"],
                "destino": str(destino),
                "status": "sucesso"
            })

        except Exception as e:
            print(f"  ❌ Erro: {e}\n")
            memoria.append({
                "arquivo": arquivo.name,
                "status": "erro",
                "erro": str(e)
            })

    # Salva relatório (memória do agente persistida em disco)
    salvar_relatorio(memoria)

    # Resumo final
    sucessos = sum(1 for m in memoria if m["status"] == "sucesso")
    erros = len(memoria) - sucessos

    print("=" * 60)
    print(f"✨ AGENTE FINALIZADO")
    print(f"   ✅ Sucessos: {sucessos}")
    print(f"   ❌ Erros: {erros}")
    print(f"   📄 Relatório: relatorio.json")
    print("=" * 60)


def salvar_relatorio(memoria: list):
    """Salva o histórico de decisões em JSON."""
    relatorio = {
        "execucao": datetime.now().isoformat(),
        "modelo_ia": MODELO_IA,
        "total_arquivos": len(memoria),
        "decisoes": memoria
    }
    with open("relatorio.json", "w", encoding="utf-8") as f:
        json.dump(relatorio, f, indent=2, ensure_ascii=False)


# ============================================================
# PONTO DE ENTRADA
# ============================================================

if __name__ == "__main__":
    executar_agente()
