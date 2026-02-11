#!/bin/bash

# Script para configurar xelatex no PATH

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  Configurando xelatex no PATH                              ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Verificar se xelatex existe
if [ -f "/Library/TeX/texbin/xelatex" ]; then
    echo "✅ xelatex encontrado em /Library/TeX/texbin/"
else
    echo "❌ xelatex não encontrado em /Library/TeX/texbin/"
    echo "💡 Instale BasicTeX primeiro: brew install --cask basictex"
    exit 1
fi

# Adicionar ao PATH temporariamente
export PATH="/Library/TeX/texbin:$PATH"

# Verificar se funcionou
if command -v xelatex &> /dev/null; then
    echo "✅ xelatex agora está no PATH!"
    echo ""
    echo "📍 Localização: $(which xelatex)"
    echo ""
    echo "⚠️  Esta configuração é TEMPORÁRIA (válida apenas nesta sessão)"
    echo ""
    echo "💡 Para tornar PERMANENTE, execute:"
    echo "   echo 'export PATH=\"/Library/TeX/texbin:\$PATH\"' >> ~/.zshrc"
    echo "   source ~/.zshrc"
    echo ""
    echo "🚀 Agora você pode gerar PDFs com:"
    echo "   jupyter nbconvert --to pdf app.ipynb"
else
    echo "❌ Erro ao adicionar xelatex ao PATH"
    exit 1
fi

