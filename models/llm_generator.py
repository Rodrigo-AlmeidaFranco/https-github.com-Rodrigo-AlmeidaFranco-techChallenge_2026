"""
Gerador de Relatórios Médicos com LLaMA-3-8B-Instruct
Usa OpenAI client com HuggingFace Router
Sem fallbacks - lança exception em caso de erro
"""

import os
from openai import OpenAI


class LLaMAGenerator:
    """Classe para geração de texto médico com LLaMA-3 via HuggingFace Router"""
    
    def __init__(self, 
                 api_key=None,
                 model="meta-llama/Meta-Llama-3-8B-Instruct"):
        """
        Inicializa o cliente OpenAI com HuggingFace Router
        
        Args:
            api_key: HuggingFace token (ou use variável HF_TOKEN)
            model: ID do modelo no HuggingFace Hub
            
        Raises:
            ValueError: Se api_key não for fornecido
        """
        print('='*60)
        print('🤖 INICIALIZANDO LLAMA-3-8B VIA HUGGINGFACE ROUTER')
        print('='*60)
        print(f'Modelo: {model}')
        print('Endpoint: https://router.huggingface.co/v1')
        
        # Obter API key (prioridade: parâmetro > variável de ambiente)
        if api_key is None:
            api_key = os.environ.get("HF_TOKEN")
            if api_key is None:
                raise ValueError(
                    "HF_TOKEN não encontrado! "
                    "Configure a variável de ambiente ou passe api_key."
                )
        
        # Criar cliente OpenAI apontando para HuggingFace Router
        self.client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=api_key
        )
        self.model = model
        
        print('✅ Cliente OpenAI + HuggingFace Router configurado!')
        print('='*60)
    
    def generate_medical_report(self, patient_data, probability, real_outcome=None):
        """
        Gera relatório médico usando LLaMA-3 via HuggingFace Router
        
        Args:
            patient_data: dict com dados do paciente
            probability: probabilidade de diabetes (0-1)
            real_outcome: diagnóstico real (0 ou 1), opcional
        
        Returns:
            str: relatório médico gerado
            
        Raises:
            Exception: Se houver erro na API do HuggingFace Router
        """
        # Extrair dados
        glucose = patient_data['Glucose']
        bmi = patient_data['BMI']
        age = patient_data['Age']
        bp = patient_data['BloodPressure']
        
        # Criar prompt em português, amigável e familiar
        user_content = f"""Olá! Preciso da sua ajuda para entender o risco de diabetes de um paciente.

Dados do paciente:
- Glicose: {glucose:.1f} mg/dL
- IMC (Índice de Massa Corporal): {bmi:.1f} kg/m²
- Idade: {age:.0f} anos
- Pressão Arterial: {bp:.1f} mmHg
- Probabilidade de Diabetes (IA): {probability*100:.1f}%
"""
        
        if real_outcome is not None:
            diagnosis = 'Diabético' if real_outcome == 1 else 'Não diabético'
            user_content += f"- Diagnóstico confirmado: {diagnosis}\n"
        
        user_content += """
Por favor, me ajude a entender de forma simples e amigável:
1. Qual o risco de diabetes desta pessoa? (Alto/Médio/Baixo)
2. O que esses números significam na prática?
3. O que pode estar aumentando ou diminuindo o risco?
4. Quais recomendações você daria para esta pessoa?

Seja claro, use linguagem simples e seja empático. Imagine que está conversando com um familiar preocupado.
"""
        
        # Chamar API via HuggingFace Router (OpenAI usa snake_case)
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "Você é um assistente médico especializado em diabetes, com uma abordagem amigável e empática. Você explica conceitos médicos de forma simples e clara, como se estivesse conversando com um familiar preocupado. Use linguagem acessível e seja compreensivo."
                },
                {
                    "role": "user",
                    "content": user_content
                }
            ],
            max_tokens=400,  # Aumentado para respostas mais completas
            temperature=0.7
        )
        
        # Extrair resposta
        generated_text = completion.choices[0].message.content
        return generated_text
    
    def generate_analysis(self, context, max_tokens=600):
        """
        Gera análise geral baseada em contexto em português, amigável e familiar
        
        Args:
            context: texto de contexto para análise
            max_tokens: máximo de tokens a gerar
        
        Returns:
            str: análise gerada
            
        Raises:
            Exception: Se houver erro na API do HuggingFace Router
        """
        # Prompt em português, amigável e com perguntas familiares
        user_content = f"""{context}

Com base nesses resultados, preciso da sua ajuda para entender:

1. **O que torna uma pessoa mais propensa a ter diabetes?**
   - Quais características (glicose, IMC, idade, etc.) aparecem mais nos casos de diabetes?
   - O que os números mostram sobre os fatores de risco?

2. **O que torna uma pessoa menos propensa a ter diabetes?**
   - Quais valores são mais seguros?
   - O que diferencia quem não tem diabetes?

3. **Por que o modelo às vezes erra?**
   - Por que algumas pessoas são classificadas como diabéticas mas não são (falsos positivos)?
   - Por que algumas pessoas diabéticas não são detectadas (falsos negativos)?
   - O que podemos aprender com esses erros?

4. **O que isso significa na prática?**
   - Quais são os principais fatores de risco que devemos observar?
   - O que as pessoas podem fazer para reduzir o risco?

Por favor, explique de forma clara, amigável e prática. Use linguagem simples, como se estivesse conversando com alguém da família que quer entender melhor sobre diabetes. Seja empático e dê exemplos práticos quando possível.
"""
        
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "Você é um especialista em análise de dados médicos e machine learning, com uma abordagem amigável e didática. Você explica resultados técnicos de forma simples e clara, respondendo perguntas como se estivesse conversando com familiares interessados em entender sobre diabetes. Use linguagem acessível, seja empático e forneça insights práticos e úteis."
                },
                {
                    "role": "user",
                    "content": user_content
                }
            ],
            max_tokens=max_tokens,
            temperature=0.7
        )
        
        analysis = completion.choices[0].message.content
        return analysis
