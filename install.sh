#!/bin/bash
# Script de instalação rápida do Agente Organizador
# Para Linux e Mac

echo "🤖 Instalando Agente Organizador de Arquivos com IA..."
echo ""

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Instale Python 3.8+ primeiro."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo ""

# Cria ambiente virtual
echo "📦 Criando ambiente virtual..."
python3 -m venv venv

# Ativa ambiente virtual
echo "🔌 Ativando ambiente virtual..."
source venv/bin/activate

# Instala dependências
echo "⬇️  Instalando dependências..."
pip install -r requirements.txt --quiet

echo ""
echo "✨ Instalação concluída!"
echo ""
echo "📋 Próximos passos:"
echo "  1. Configure sua chave da API:"
echo "     cp .env.example .env"
echo "     # Edite o .env e cole sua chave do Anthropic"
echo ""
echo "  2. Coloque arquivos na pasta 'entrada/'"
echo ""
echo "  3. Execute o agente:"
echo "     source venv/bin/activate  # se não estiver ativo"
echo "     python agente.py"
echo ""
