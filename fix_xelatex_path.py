"""
Script para corrigir o PATH do xelatex no ambiente Jupyter
Execute este script ANTES de usar nbconvert no Jupyter
"""

import os
import subprocess
import sys

def fix_xelatex_path():
    """Adiciona /Library/TeX/texbin ao PATH e verifica xelatex"""
    
    print("="*70)
    print("🔧 CORRIGINDO PATH DO XELATEX PARA JUPYTER")
    print("="*70)
    print()
    
    # Caminho do xelatex
    xelatex_path = "/Library/TeX/texbin/xelatex"
    texbin_dir = "/Library/TeX/texbin"
    
    # Verificar se o arquivo existe
    if not os.path.exists(xelatex_path):
        print(f"❌ xelatex não encontrado em {xelatex_path}")
        print("💡 Instale BasicTeX primeiro: brew install --cask basictex")
        return False
    
    print(f"✅ xelatex encontrado em {xelatex_path}")
    
    # Verificar PATH atual
    current_path = os.environ.get('PATH', '')
    
    if texbin_dir not in current_path:
        print(f"\n📝 Adicionando {texbin_dir} ao PATH...")
        os.environ['PATH'] = f"{texbin_dir}:{current_path}"
        print("✅ PATH atualizado!")
    else:
        print(f"\n✅ {texbin_dir} já está no PATH")
    
    # Verificar se funciona
    print("\n🧪 Testando xelatex...")
    try:
        result = subprocess.run(
            ['xelatex', '--version'],
            capture_output=True,
            text=True,
            timeout=5,
            env=os.environ  # Usar PATH atualizado
        )
        
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            print(f"✅ xelatex funciona: {version}")
            print()
            print("="*70)
            print("🚀 PRONTO PARA GERAR PDFs!")
            print("="*70)
            print()
            print("No Jupyter Notebook, execute:")
            print("  import os")
            print("  os.environ['PATH'] = '/Library/TeX/texbin:' + os.environ.get('PATH', '')")
            print()
            print("Depois:")
            print("  !jupyter nbconvert --to pdf app.ipynb")
            print()
            return True
        else:
            print(f"❌ xelatex retornou erro: {result.stderr}")
            return False
            
    except FileNotFoundError:
        print("❌ xelatex não encontrado no PATH")
        print()
        print("💡 SOLUÇÃO:")
        print("1. No terminal, execute:")
        print("   export PATH=\"/Library/TeX/texbin:$PATH\"")
        print()
        print("2. Ou adicione ao ~/.zshrc:")
        print("   echo 'export PATH=\"/Library/TeX/texbin:$PATH\"' >> ~/.zshrc")
        print("   source ~/.zshrc")
        return False
    except Exception as e:
        print(f"❌ Erro ao testar xelatex: {e}")
        return False

if __name__ == "__main__":
    success = fix_xelatex_path()
    sys.exit(0 if success else 1)

