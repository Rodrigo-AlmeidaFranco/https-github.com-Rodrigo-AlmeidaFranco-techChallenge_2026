"""
Script alternativo para gerar PDF do notebook sem xelatex
Usa HTML como intermediário e depois converte para PDF
"""

import subprocess
import sys
import os

def gerar_pdf_html(nome_notebook="app.ipynb"):
    """
    Gera PDF via HTML (alternativa quando xelatex não está disponível)
    Requer: wkhtmltopdf ou weasyprint
    """
    print("="*60)
    print("📄 GERANDO PDF DO NOTEBOOK")
    print("="*60)
    
    # Método 1: Tentar via HTML + wkhtmltopdf
    if os.system("which wkhtmltopdf > /dev/null 2>&1") == 0:
        print("\n✅ Método 1: Usando wkhtmltopdf")
        print(f"Convertendo {nome_notebook} → HTML → PDF...")
        
        # Gerar HTML primeiro
        cmd_html = f"jupyter nbconvert --to html {nome_notebook}"
        print(f"\n📝 Passo 1: Gerando HTML...")
        result = subprocess.run(cmd_html.split(), capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ Erro ao gerar HTML: {result.stderr}")
            return False
        
        # Converter HTML para PDF
        nome_html = nome_notebook.replace('.ipynb', '.html')
        nome_pdf = nome_notebook.replace('.ipynb', '.pdf')
        
        cmd_pdf = f"wkhtmltopdf {nome_html} {nome_pdf}"
        print(f"📄 Passo 2: Convertendo HTML → PDF...")
        result = subprocess.run(cmd_pdf.split(), capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"\n✅ PDF gerado com sucesso: {nome_pdf}")
            return True
        else:
            print(f"❌ Erro ao converter para PDF: {result.stderr}")
    
    # Método 2: Tentar via weasyprint
    try:
        import weasyprint
        print("\n✅ Método 2: Usando weasyprint")
        print(f"Convertendo {nome_notebook} → HTML → PDF...")
        
        # Gerar HTML primeiro
        cmd_html = f"jupyter nbconvert --to html {nome_notebook}"
        result = subprocess.run(cmd_html.split(), capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ Erro ao gerar HTML: {result.stderr}")
            return False
        
        # Converter HTML para PDF usando weasyprint
        nome_html = nome_notebook.replace('.ipynb', '.html')
        nome_pdf = nome_notebook.replace('.ipynb', '.pdf')
        
        print(f"📄 Convertendo HTML → PDF com weasyprint...")
        weasyprint.HTML(filename=nome_html).write_pdf(nome_pdf)
        
        print(f"\n✅ PDF gerado com sucesso: {nome_pdf}")
        return True
        
    except ImportError:
        print("\n⚠️  weasyprint não instalado")
    
    # Método 3: Instruções para instalar xelatex
    print("\n" + "="*60)
    print("❌ NENHUM MÉTODO DISPONÍVEL")
    print("="*60)
    print("\n📋 OPÇÕES PARA GERAR PDF:")
    print("\n1️⃣  Instalar xelatex (RECOMENDADO):")
    print("   bash install_xelatex.sh")
    print("   Depois: jupyter nbconvert --to pdf app.ipynb")
    print("\n2️⃣  Instalar wkhtmltopdf:")
    print("   brew install wkhtmltopdf")
    print("   Depois execute este script novamente")
    print("\n3️⃣  Instalar weasyprint:")
    print("   pip install weasyprint")
    print("   Depois execute este script novamente")
    print("\n4️⃣  Usar HTML diretamente:")
    print("   jupyter nbconvert --to html app.ipynb")
    print("   Abra o HTML no navegador e imprima como PDF")
    
    return False

if __name__ == "__main__":
    nome_notebook = sys.argv[1] if len(sys.argv) > 1 else "app.ipynb"
    gerar_pdf_html(nome_notebook)

