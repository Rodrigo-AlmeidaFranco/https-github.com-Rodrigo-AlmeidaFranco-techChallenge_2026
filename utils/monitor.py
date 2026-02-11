"""
Sistema de Monitoramento para Pipeline de ML
Tracking de performance e métricas
"""

import time
from datetime import datetime
import psutil


class MLMonitor:
    """Sistema de monitoramento para pipeline de ML"""
    
    def __init__(self):
        self.logs = []
        self.start_time = time.time()
        self.metrics = {}
        print('='*60)
        print('📊 SISTEMA DE MONITORAMENTO INICIADO')
        print('='*60)
        print(f'Timestamp: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        print(f'CPU Cores: {psutil.cpu_count()}')
        print(f'Memória Total: {psutil.virtual_memory().total / (1024**3):.1f} GB')
        print('='*70 + '\n')
    
    def log_step(self, step_name, status='INFO'):
        """Registra início de uma etapa"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_entry = {
            'timestamp': timestamp,
            'step': step_name,
            'status': status,
            'start_time': time.time()
        }
        self.logs.append(log_entry)
        
        icon = {'INFO': '▶️', 'SUCCESS': '✅', 'WARNING': '⚠️', 'ERROR': '❌'}[status]
        print(f'{icon} [{timestamp}] {step_name}')
        return log_entry
    
    def log_metric(self, step_name, metrics, duration=None):
        """Registra métricas de uma etapa"""
        self.metrics[step_name] = {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'metrics': metrics,
            'duration': duration
        }
        
        print(f'   📊 Métricas:')
        for key, value in metrics.items():
            if isinstance(value, float):
                print(f'      • {key}: {value:.4f}')
            else:
                print(f'      • {key}: {value}')
        
        if duration:
            print(f'   ⏱️  Tempo: {duration:.2f}s')
        print()
    
    def track_resources(self):
        """Monitora recursos do sistema"""
        cpu_percent = psutil.cpu_percent(interval=1)
        mem = psutil.virtual_memory()
        
        return {
            'cpu_percent': cpu_percent,
            'memory_used_gb': mem.used / (1024**3),
            'memory_percent': mem.percent
        }
    
    def log_resources(self, step_name):
        """Registra uso de recursos"""
        resources = self.track_resources()
        print(f'   💻 Recursos ({step_name}):')
        print(f'      • CPU: {resources["cpu_percent"]:.1f}%')
        print(f'      • Memória: {resources["memory_used_gb"]:.2f}GB ({resources["memory_percent"]:.1f}%)')
        print()
    
    def summary(self):
        """Gera relatório final"""
        total_time = time.time() - self.start_time
        
        print('\n' + '='*60)
        print('📊 RELATÓRIO DE MONITORAMENTO - RESUMO FINAL')
        print('='*60)
        print(f'\n⏱️  Tempo Total de Execução: {total_time:.2f}s ({total_time/60:.2f} min)')
        print(f'📝 Total de Etapas: {len(self.logs)}')
        print(f'📈 Métricas Coletadas: {len(self.metrics)}')
        
        if self.metrics:
            print('\n🎯 PRINCIPAIS MÉTRICAS:')
            print('-'*60)
            for step, data in self.metrics.items():
                print(f'\n{step}:')
                for key, value in data['metrics'].items():
                    if isinstance(value, float):
                        print(f'  • {key}: {value:.4f}')
                    else:
                        print(f'  • {key}: {value}')
        
        resources = self.track_resources()
        print('\n💻 RECURSOS FINAIS:')
        print('-'*60)
        print(f'CPU: {resources["cpu_percent"]:.1f}%')
        print(f'Memória: {resources["memory_used_gb"]:.2f}GB ({resources["memory_percent"]:.1f}%)')
        print('='*60)



