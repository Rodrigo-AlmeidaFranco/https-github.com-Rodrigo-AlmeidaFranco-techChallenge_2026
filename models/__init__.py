"""
Pacote Models - Modelos e Otimizadores
"""

from .llm_generator import LLaMAGenerator
from .genetic_optimizer import otimizar_com_ga, criar_fitness_function

__all__ = [
    'LLaMAGenerator',
    'otimizar_com_ga',
    'criar_fitness_function'
]



