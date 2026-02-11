"""
Otimização de Hiperparâmetros com Algoritmos Genéticos
"""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from geneticalgorithm import geneticalgorithm as ga


def criar_fitness_function(X_train, y_train, cv=3, scoring='f1'):
    """
    Cria função de fitness para otimização
    
    Args:
        X_train: dados de treino
        y_train: labels de treino
        cv: número de folds para cross-validation
        scoring: métrica a otimizar
    
    Returns:
        função de fitness
    """
    def fitness_function(params):
        """
        Função de fitness para otimizar hiperparâmetros do Random Forest
        Params: [n_estimators, max_depth, min_samples_leaf, min_samples_split]
        """
        try:
            # Converter parâmetros contínuos para inteiros
            n_estimators = int(params[0])
            max_depth = int(params[1])
            min_samples_leaf = int(params[2])
            min_samples_split = int(params[3])
            
            # Criar e treinar modelo
            rf_temp = RandomForestClassifier(
                n_estimators=n_estimators,
                max_depth=max_depth,
                min_samples_leaf=min_samples_leaf,
                min_samples_split=min_samples_split,
                class_weight='balanced',
                random_state=42,
                n_jobs=-1
            )
            
            # Validação cruzada para evitar overfitting
            scores = cross_val_score(
                rf_temp, X_train, y_train, 
                cv=cv, scoring=scoring, n_jobs=-1
            )
            
            # Retornar negativo porque o AG minimiza (queremos maximizar F1)
            return -scores.mean()
        except:
            return 1000  # Penalidade alta para parâmetros inválidos
    
    return fitness_function


def otimizar_com_ga(
    X_train, 
    y_train, 
    varbound=None,
    population_size=15,
    max_iterations=20,
    mutation_prob=0.2,
    crossover_prob=0.8,
    verbose=True
):
    """
    Otimiza hiperparâmetros usando Algoritmos Genéticos
    
    Args:
        X_train: dados de treino
        y_train: labels de treino
        varbound: limites dos parâmetros [[min, max], ...]
        population_size: tamanho da população
        max_iterations: número de gerações
        mutation_prob: probabilidade de mutação
        crossover_prob: probabilidade de cruzamento
        verbose: se True, imprime progresso
    
    Returns:
        dict: melhores parâmetros e modelo otimizado
    """
    # Limites padrão se não fornecidos
    if varbound is None:
        varbound = np.array([
            [50, 500],      # n_estimators: 50 a 500
            [5, 30],        # max_depth: 5 a 30
            [1, 10],        # min_samples_leaf: 1 a 10
            [2, 20]         # min_samples_split: 2 a 20
        ])
    
    if verbose:
        print('\n🔍 Configurando o Algoritmo Genético...')
        print('-'*60)
        print(f'População: {population_size} indivíduos')
        print(f'Gerações: {max_iterations}')
        num_combinacoes = int(np.prod([v[1]-v[0] for v in varbound]))
        print(f'Espaço de busca: {num_combinacoes:,} combinações possíveis')
        print('\n⏳ Executando otimização...')
        print('-'*60)
    
    # Criar função fitness
    fitness_function = criar_fitness_function(X_train, y_train)
    
    # Configurar algoritmo genético
    algorithm_param = {
        'max_num_iteration': max_iterations,
        'population_size': population_size,
        'mutation_probability': mutation_prob,
        'elit_ratio': 0.1,
        'crossover_probability': crossover_prob,
        'parents_portion': 0.3,
        'crossover_type': 'uniform',
        'max_iteration_without_improv': max_iterations // 4
    }
    
    # Criar e executar GA
    model_ga = ga(
        function=fitness_function,
        dimension=4,
        variable_type='int',
        variable_boundaries=varbound,
        algorithm_parameters=algorithm_param,
        function_timeout=60
    )
    
    import time
    start_time = time.time()
    model_ga.run()
    end_time = time.time()
    
    # Extrair melhores parâmetros
    best_params = model_ga.output_dict['variable']
    
    result = {
        'n_estimators': int(best_params[0]),
        'max_depth': int(best_params[1]),
        'min_samples_leaf': int(best_params[2]),
        'min_samples_split': int(best_params[3]),
        'best_score': -model_ga.output_dict['function'],  # Negativo porque minimizamos
        'execution_time': end_time - start_time,
        'convergence': model_ga.report
    }
    
    if verbose:
        print(f'\n✅ Otimização concluída em {result["execution_time"]:.1f} segundos!')
        print('='*60)
        print('\n🎯 MELHORES HIPERPARÂMETROS:')
        print('-'*60)
        print(f"  • n_estimators: {result['n_estimators']}")
        print(f"  • max_depth: {result['max_depth']}")
        print(f"  • min_samples_leaf: {result['min_samples_leaf']}")
        print(f"  • min_samples_split: {result['min_samples_split']}")
        print(f"  • F1-Score (CV): {result['best_score']:.4f}")
        print('='*60)
    
    return result



