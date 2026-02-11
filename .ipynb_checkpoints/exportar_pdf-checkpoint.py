"""
Script simples para exportar notebook Jupyter como PDF
Usa HTML como intermediário (não precisa de xelatex)
"""

import subprocess
import sys
import os
import webbrowser
from pathlib import Path

def exportar_para_pdf(nome_notebook="app.ipynb", metodo="html"):
    """
    Exporta notebook para PDF usando diferentes métodos
    
    Args:
        nome_notebook: Nome do arquivo .ipynb
        metodo: "html" (gera HTML e abre), "pdf_direto" (tenta PDF direto)
    """
    print("="*70)
    print("📄 EXPORTANDO NOTEBOOK PARA PDF")
    print("="*70)
    
    if not os.path.exists(nome_notebook):
        print(f"❌ Arquivo não encontrado: {nome_notebook}")
        return False
    
    if metodo == "html":
        # Método 1: Gerar HTML e abrir (mais simples)
        print("\n📝 Método 1: Gerando HTML...")
        nome_html = nome_notebook.replace('.ipynb', '.html')
        
        try:
            result = subprocess.run(
                ['jupyter', 'nbconvert', '--to', 'html', nome_notebook],
                capture_output=True,
                text=True,
                check=True
            )
            
            if os.path.exists(nome_html):
                print(f"✅ HTML gerado: {nome_html}")
                print("\n💡 INSTRUÇÕES:")
                print("1. O arquivo HTML foi gerado e será aberto no navegador")
                print("2. No navegador, pressione Cmd+P (Mac) ou Ctrl+P (Windows/Linux)")
                print("3. Escolha 'Salvar como PDF' como destino")
                print("4. Clique em 'Salvar'")
                
                # Abrir no navegador
                caminho_absoluto = os.path.abspath(nome_html)
                print(f"\n🌐 Abrindo {caminho_absoluto} no navegador...")
                webbrowser.open(f'file://{caminho_absoluto}')
                
                return True
            else:
                print(f"❌ HTML não foi gerado")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Erro ao gerar HTML: {e.stderr}")
            return False
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False
    
    elif metodo == "pdf_direto":
        # Método 2: Tentar PDF direto (requer xelatex)
        print("\n📄 Método 2: Tentando gerar PDF direto...")
        
        try:
            result = subprocess.run(
                ['jupyter', 'nbconvert', '--to', 'pdf', nome_notebook],
                capture_output=True,
                text=True
            )
            
            nome_pdf = nome_notebook.replace('.ipynb', '.pdf')
            if os.path.exists(nome_pdf):
                print(f"✅ PDF gerado: {nome_pdf}")
                return True
            else:
                print("❌ PDF não foi gerado")
                print("\n💡 Tente usar o método HTML:")
                print("   python exportar_pdf.py app.ipynb html")
                return False
                
        except Exception as e:
            print(f"❌ Erro: {e}")
            print("\n💡 Tente usar o método HTML:")
            print("   python exportar_pdf.py app.ipynb html")
            return False

if __name__ == "__main__":
    nome_notebook = sys.argv[1] if len(sys.argv) > 1 else "app.ipynb"
    metodo = sys.argv[2] if len(sys.argv) > 2 else "html"
    
    exportar_para_pdf(nome_notebook, metodo)

