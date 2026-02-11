#!/bin/bash

# Script para instalar BasicTeX (inclui xelatex) no macOS
# Execute com: bash install_xelatex.sh

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  Instalando BasicTeX para gerar PDFs do Jupyter Notebook  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Verificar se Homebrew está instalado
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew não encontrado!"
    echo "Instale o Homebrew primeiro: https://brew.sh"
    exit 1
fi

echo "📦 Instalando BasicTeX (pode demorar alguns minutos)..."
brew install --cask basictex

echo ""
echo "⏳ Aguardando instalação..."
sleep 5

# Adicionar ao PATH
echo ""
echo "🔧 Configurando PATH..."
export PATH="/Library/TeX/texbin:$PATH"

# Verificar instalação
if command -v xelatex &> /dev/null; then
    echo ""
    echo "✅ xelatex instalado com sucesso!"
    echo ""
    echo "Para usar permanentemente, adicione ao seu ~/.zshrc:"
    echo 'export PATH="/Library/TeX/texbin:$PATH"'
    echo ""
    echo "Ou execute antes de gerar PDFs:"
    echo 'export PATH="/Library/TeX/texbin:$PATH"'
    echo ""
    echo "🚀 Agora você pode gerar PDFs com:"
    echo "   jupyter nbconvert --to pdf app.ipynb"
else
    echo ""
    echo "⚠️  xelatex não encontrado no PATH."
    echo "Tente adicionar manualmente:"
    echo 'export PATH="/Library/TeX/texbin:$PATH"'
    echo ""
    echo "Ou reinicie o terminal e tente novamente."
fi

