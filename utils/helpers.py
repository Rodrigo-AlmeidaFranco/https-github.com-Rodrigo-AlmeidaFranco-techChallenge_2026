"""
Funções Utilitárias para o Projeto
Código reutilizável para visualização e avaliação
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score, 
    recall_score, 
    precision_score, 
    f1_score,
    confusion_matrix
)


def print_header(title, char='=', width=70):
    """Imprime cabeçalho formatado"""
    print('\n' + char * width)
    padding = (width - len(title)) // 2
    print(' ' * padding + title)
    print(char * width + '\n')


def print_metrics(metrics_dict, title=None):
    """Imprime métricas em formato tabular"""
    if title:
        print(f'\n📊 {title}')
        print('-' * 50)
    for key, value in metrics_dict.items():
        if isinstance(value, float):
            print(f'  • {key:<20} {value:.4f} ({value*100:.2f}%)')
        else:
            print(f'  • {key:<20} {value}')
    print()


def compare_models(models_dict, y_test, metric_names=['Accuracy', 'Recall', 'Precision', 'F1']):
    """
    Compara múltiplos modelos e retorna DataFrame com métricas
    
    Args:
        models_dict: {nome: predictions}
        y_test: labels verdadeiros
        metric_names: lista de métricas a calcular
    
    Returns:
        DataFrame com comparação
    """
    results = []
    for name, y_pred in models_dict.items():
        metrics = {
            'Modelo': name,
            'Accuracy': accuracy_score(y_test, y_pred),
            'Recall': recall_score(y_test, y_pred),
            'Precision': precision_score(y_test, y_pred),
            'F1': f1_score(y_test, y_pred)
        }
        results.append(metrics)
    
    return pd.DataFrame(results)


def plot_confusion_matrix(y_true, y_pred, title='Matriz de Confusão', ax=None):
    """Plota matriz de confusão formatada"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 5))
    
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['Não', 'Sim'], yticklabels=['Não', 'Sim'])
    ax.set_title(title, fontweight='bold', fontsize=12)
    ax.set_ylabel('Real')
    ax.set_xlabel('Predito')
    return ax


def evaluate_model(name, y_true, y_pred, verbose=True):
    """
    Avalia modelo e retorna métricas completas
    
    Args:
        name: nome do modelo
        y_true: labels verdadeiros
        y_pred: predições
        verbose: se True, imprime resultados
    
    Returns:
        dict com métricas
    """
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'recall': recall_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred),
        'f1': f1_score(y_true, y_pred)
    }
    
    if verbose:
        print_metrics(metrics, title=f'Métricas - {name}')
    
    return metrics



