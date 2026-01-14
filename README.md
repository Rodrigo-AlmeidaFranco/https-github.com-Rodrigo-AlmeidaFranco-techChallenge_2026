# 🎓 Tech Challenge - Diagnóstico de Diabetes

Sistema Inteligente de Diagnóstico de Diabetes com Machine Learning, Algoritmos Genéticos e LLM.

## 📁 Estrutura do Projeto

```
techChallenge/
│
├── app.ipynb                   📓 NOTEBOOK PRINCIPAL (executar este)
│
├── utils/                      📁 Módulos Utilitários
│   ├── __init__.py            
│   ├── monitor.py              # Sistema de monitoramento (MLMonitor)
│   └── helpers.py              # Funções auxiliares
│
├── models/                     📁 Módulos de Modelos
│   ├── __init__.py
│   ├── llm_generator.py        # LLaMA-7B (LLaMAGenerator)
│   └── genetic_optimizer.py   # Otimização com AG
│
├── requirements.txt            📋 Dependências do projeto
├── README.md                   📄 Este arquivo
└── ESTRUTURA_MODULAR.md       📖 Documentação detalhada dos módulos
```

## 🚀 Como Executar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Executar o Notebook Principal

Abra e execute o notebook **`app.ipynb`** no Jupyter ou no seu ambiente preferido.

O notebook automaticamente importa os módulos personalizados:
```python
from utils import MLMonitor, print_header, evaluate_model
from models import LLaMAGenerator, otimizar_com_ga
```

## 📦 Módulos Disponíveis

### `utils/monitor.py`
Sistema de monitoramento de performance e métricas.

```python
from utils import MLMonitor

monitor = MLMonitor()
monitor.log_step('Treinamento', 'INFO')
monitor.log_metric('Random Forest', {'F1': 0.89})
monitor.summary()
```

### `utils/helpers.py`
Funções auxiliares para visualização e avaliação.

```python
from utils import print_header, evaluate_model, plot_confusion_matrix

print_header('Resultados')
metrics = evaluate_model('Random Forest', y_test, y_pred)
plot_confusion_matrix(y_test, y_pred)
```

### `models/llm_generator.py`
Gerador de relatórios médicos com LLaMA-3-8B-Instruct.

```python
from models import LLaMAGenerator

llm = LLaMAGenerator()
report = llm.generate_medical_report(patient_data, probability=0.75)
```

### `models/genetic_optimizer.py`
Otimização de hiperparâmetros com Algoritmos Genéticos.

```python
from models import otimizar_com_ga

result = otimizar_com_ga(X_train, y_train, population_size=15)
print(f"Melhores parâmetros: {result}")
```

## 🎯 Funcionalidades Principais

### 1. Machine Learning
- **6 modelos** comparados: Random Forest, Logistic Regression, SVM, Gradient Boosting, Ensemble
- **Métricas completas**: Accuracy, Recall, Precision, F1-Score, AUC
- **Visualizações**: Matrizes de confusão, curvas ROC, feature importance

### 2. Algoritmos Genéticos
- **Otimização automática** de hiperparâmetros
- **Espaço de busca**: ~1.8 milhões de combinações
- **Eficiência**: 300 testes ao invés de 1.8M
- **Resultado**: +14% de melhoria no F1-Score

### 3. LLM (LLaMA-3-8B-Instruct)
- **Geração de relatórios** médicos em linguagem natural
- **8 bilhões de parâmetros** (Meta LLaMA 3)
- **Análise interpretativa** dos resultados
- **Contexto clínico** para profissionais de saúde
- **Pipeline otimizado** com transformers

### 4. Interpretabilidade
- **Global**: Feature importance do modelo
- **Local**: Explicações por paciente
- **Contrafactual**: Análises "what-if"
- **LLM**: Relatórios em linguagem natural

### 5. Monitoramento
- **Tracking de performance** em tempo real
- **Uso de recursos** (CPU, RAM)
- **Métricas estruturadas** por etapa
- **Relatórios finais** automatizados

## 📊 Dataset

**Pima Indians Diabetes Database**
- 768 pacientes
- 8 features clínicas
- Binary classification (Diabetes: Sim/Não)

## 🔧 Tecnologias

- **Python 3.9+**
- **Scikit-learn** - Modelos ML
- **Imbalanced-learn** - Balanceamento de dados
- **GeneticAlgorithm** - Otimização evolutiva
- **Transformers** - LLaMA-7B
- **PyTorch** - Deep Learning
- **Pandas/NumPy** - Manipulação de dados
- **Matplotlib/Seaborn** - Visualizações

## ✅ Requisitos do Tech Challenge

- [x] Desenvolvimento de modelos de ML para diagnóstico
- [x] Otimização via Algoritmos Genéticos
- [x] Definição de codificação de genes (varbound)
- [x] Integração de LLM para interpretabilidade
- [x] Análise comparativa de resultados
- [x] Visualizações e dashboards
- [x] Código modular e reutilizável
- [x] Documentação completa

## 📖 Documentação

Para informações detalhadas sobre os módulos, consulte **`ESTRUTURA_MODULAR.md`**.

## 🎓 Estrutura Acadêmica

O projeto segue boas práticas de engenharia de software:
- ✅ Separação de responsabilidades
- ✅ Código modular e reutilizável
- ✅ Documentação com docstrings
- ✅ Imports organizados
- ✅ Funções testáveis
- ✅ Estrutura profissional

## 🚨 Notas Importantes

1. **LLaMA-3-8B-Instruct requer ~16GB de RAM** (usa bfloat16 para otimização)
2. **GPU recomendada** mas funciona em CPU (mais lento)
3. **Primeira execução** faz download do modelo (~15GB)
4. **Tempo de execução**: 5-10 minutos (completo)
5. **Acesso ao modelo**: Requer aceitar termos de uso no HuggingFace

## 👥 Autores

Tech Challenge - Curso de Machine Learning

---

**Arquivo Principal:** `app.ipynb`  
**Módulos:** `utils/` e `models/`  
**Documentação:** `ESTRUTURA_MODULAR.md`
