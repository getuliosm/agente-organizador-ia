"""
prompts.py — Engenharia de Prompt
==================================
Este arquivo concentra os prompts usados pelo agente.
Manter os prompts separados do código é uma boa prática:
- Facilita ajustar o comportamento da IA sem mexer na lógica
- Deixa claro quais técnicas de engenharia de prompt foram usadas
- Permite versionar e testar prompts diferentes

TÉCNICAS DE ENGENHARIA DE PROMPT APLICADAS AQUI:
-------------------------------------------------
1. PERSONA: dizemos pra IA "quem ela é" (um classificador)
2. TAREFA CLARA: explicamos exatamente o que ela deve fazer
3. CONTEXTO: passamos as categorias disponíveis
4. FORMATO DE SAÍDA: forçamos JSON pra ser lido pelo código
5. RESTRIÇÕES: dizemos o que ela NÃO deve fazer (inventar categoria)
6. EXEMPLOS (few-shot): mostramos casos pra ela entender o padrão
"""


def montar_prompt_classificacao(info_arquivo: str, categorias: list) -> str:
    """
    Monta o prompt que vai ser enviado pra IA classificar um arquivo.

    Recebe:
        info_arquivo: texto com nome e amostra do conteúdo do arquivo
        categorias: lista de categorias válidas

    Retorna:
        string do prompt pronto pra mandar pro Claude
    """
    categorias_str = "\n".join(f"- {c}" for c in categorias)

    prompt = f"""Você é um agente especialista em organização de arquivos.
Sua tarefa é analisar um arquivo e decidir em qual pasta ele deve ser guardado.

CATEGORIAS DISPONÍVEIS (escolha EXATAMENTE uma destas, sem inventar):
{categorias_str}

EXEMPLOS de classificações corretas:
- Arquivo "nota_fiscal_123.pdf" com texto "Nota Fiscal Eletrônica" → documentos_fiscais
- Arquivo "main.py" com código Python → codigo
- Arquivo "aula_python.md" com anotações de curso → estudos
- Arquivo "foto_aniversario.jpg" → midia

ARQUIVO A SER CLASSIFICADO:
---
{info_arquivo}
---

REGRAS:
1. Você DEVE escolher uma categoria EXATAMENTE como está na lista acima
2. Se não tiver certeza, use "outros"
3. Responda APENAS com JSON válido, sem texto antes ou depois, sem ```

FORMATO DA RESPOSTA (JSON):
{{"categoria": "nome_da_categoria", "confianca": "alta|media|baixa", "motivo": "explicação curta"}}"""

    return prompt
