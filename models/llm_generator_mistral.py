"""
Gerador de Relatórios Médicos com Mistral-7B-Instruct (Open Source, sem autenticação)
"""

import torch
import transformers


class LLaMAGenerator:
    """Classe para geração de texto médico com Mistral-7B-Instruct (Open Source)"""
    
    def __init__(self, model_id="mistralai/Mistral-7B-Instruct-v0.3", seed=42):
        """
        Inicializa o modelo Mistral-7B usando pipeline
        
        Args:
            model_id: ID do modelo no HuggingFace (sem autenticação necessária)
            seed: seed para reprodutibilidade
        """
        print('='*60)
        print('🤖 INICIALIZANDO MISTRAL-7B-INSTRUCT (OPEN SOURCE)')
        print('='*60)
        print('⚠️  Sem necessidade de autenticação HuggingFace')
        
        # Configurar seed
        transformers.set_seed(seed)
        
        # Criar pipeline de geração de texto
        print(f'Carregando modelo {model_id}...')
        print('⚠️  Isso pode demorar (modelo tem 7B parâmetros)')
        
        self.pipeline = transformers.pipeline(
            "text-generation",
            model=model_id,
            model_kwargs={"torch_dtype": torch.bfloat16},
            device_map="auto",
        )
        
        print('✅ Mistral-7B-Instruct carregado!')
        print(f'Device: {self.pipeline.device}')
        print('='*60)
    
    def generate_medical_report(self, patient_data, probability, real_outcome=None):
        """
        Gera relatório médico usando Mistral-7B-Instruct
        
        Args:
            patient_data: dict com dados do paciente
            probability: probabilidade de diabetes (0-1)
            real_outcome: diagnóstico real (0 ou 1), opcional
        
        Returns:
            str: relatório médico gerado
        """
        # Extrair dados
        glucose = patient_data['Glucose']
        bmi = patient_data['BMI']
        age = patient_data['Age']
        bp = patient_data['BloodPressure']
        
        # Criar prompt para Mistral (formato de instrução simples)
        prompt = f"""<s>[INST] You are a medical AI assistant specialized in diabetes diagnosis. Provide clear, professional, and evidence-based medical assessments.

Generate a medical report for diabetes risk assessment.

Patient Data:
- Glucose: {glucose:.1f} mg/dL
- BMI: {bmi:.1f} kg/m²
- Age: {age:.0f} years
- Blood Pressure: {bp:.1f} mmHg
- AI Diabetes Probability: {probability*100:.1f}%
"""
        
        if real_outcome is not None:
            diagnosis = 'Diabetic' if real_outcome == 1 else 'Non-diabetic'
            prompt += f"- Confirmed Diagnosis: {diagnosis}\n"
        
        prompt += """
Provide a concise clinical analysis including:
1. Risk assessment based on the metrics
2. Key clinical indicators
3. Recommended actions [/INST]"""
        
        # Gerar relatório
        outputs = self.pipeline(
            prompt,
            max_new_tokens=300,
            do_sample=True,
            temperature=0.6,
            top_p=0.9,
            return_full_text=False  # Retornar apenas texto gerado
        )
        
        # Extrair resposta
        generated_text = outputs[0]["generated_text"]
        
        return generated_text
    
    def generate_analysis(self, context, max_tokens=500):
        """
        Gera análise geral baseada em contexto
        
        Args:
            context: texto de contexto para análise
            max_tokens: máximo de tokens a gerar
        
        Returns:
            str: análise gerada
        """
        prompt = f"""<s>[INST] You are a medical data scientist specialized in machine learning model analysis. Provide objective, technical, and clinically relevant insights.

{context} [/INST]"""
        
        outputs = self.pipeline(
            prompt,
            max_new_tokens=max_tokens,
            do_sample=True,
            temperature=0.6,
            top_p=0.9,
            return_full_text=False
        )
        
        # Extrair resposta
        analysis = outputs[0]["generated_text"]
        
        return analysis



