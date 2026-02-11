# Classificação de Diabetes - Refinamento Avançado

## Objetivo
Reduzir falsos negativos (diabéticos não detectados) usando técnicas avançadas de ML.

## Resultados

### Baseline vs Refinado
| Métrica | Baseline | Refinado | Melhoria |
|---------|----------|----------|----------|
| **Falsos Negativos** | 22 | **3** | **-86.4%** |
| **Recall** | 59.26% | **94.44%** | +35.19% |
| **F1-Score** | 63.37% | 69.86% | +6.50% |
| **ROC-AUC** | 81.66% | 82.65% | +0.99% |

**19 diabéticos salvos!**

## 7 Técnicas Aplicadas

1. **KNN Imputer** - Imputação inteligente baseada em vizinhos
2. **Feature Engineering** - 3 novas features de interação
3. **RobustScaler** - Normalização resistente a outliers
4. **ADASYN** - Balanceamento adaptativo de classes
5. **Ensemble** - Combinação de RF + Logistic + SVM
6. **Threshold Otimizado** - Custo médico (FN = 5x FP)
7. **Cross-Validation** - Estabilidade validada

## Como Executar

### Opção 1: Notebook
```bash
jupyter notebook diabetes_refinamento_simples.ipynb
```
Execute todas as células (Kernel → Restart & Run All)

### Opção 2: Linha de Comando
```bash
jupyter nbconvert --to notebook --execute diabetes_refinamento_simples.ipynb
```

## Dependências
```bash
pip install -r requirements.txt
```

## Dataset
Pima Indians Diabetes Database (Kaggle)
- 768 pacientes
- 8 features clínicas
- Target: Outcome (0 = não diabético, 1 = diabético)

## Técnicas Avançadas Implementadas

### 1. KNN Imputer
Substitui zeros biologicamente impossíveis por valores baseados nos K=5 vizinhos mais próximos.

### 2. Feature Engineering
- `BMI_Age`: Interação entre IMC e idade
- `Glucose_Insulin`: Relação glicose-insulina
- `BP_Age`: Pressão sanguínea ajustada por idade

### 3. RobustScaler
Usa mediana e IQR ao invés de média, resistente a outliers.

### 4. ADASYN
Synthetic sampling adaptativo que foca em casos difíceis de classificar.

### 5. Ensemble Voting
- Random Forest (peso 2)
- Logistic Regression (peso 1)
- SVM RBF (peso 1)

### 6. Threshold com Custo Médico
- FN (diabético não detectado) = custo 5x
- FP (alarme falso) = custo 1x
- Threshold otimizado: 0.3

### 7. Cross-Validation
5-fold CV com recall médio de 84.49% (+/- 2.5%)

## Arquivos

- `diabetes_refinamento_simples.ipynb` - Notebook principal
- `diabetes_refinamento_executado.ipynb` - Com outputs
- `requirements.txt` - Dependências
- `README.md` - Esta documentação

## Próximos Passos

Para melhorar ainda mais:
- Testar outros algoritmos de ensemble (XGBoost, CatBoost)
- Hyperparameter tuning com Optuna
- Análise de importância de features com SHAP
- Validação em dataset externo
