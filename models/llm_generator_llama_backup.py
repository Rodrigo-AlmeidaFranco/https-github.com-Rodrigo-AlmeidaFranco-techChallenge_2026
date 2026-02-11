"""
Gerador de Relatórios Médicos com LLaMA-3.1-8B-Instruct
Suporta Tool Calling (Function Calling)
"""

import torch
import transformers
import json


class LLaMAGenerator:
    """Classe para geração de texto médico com LLaMA-3.1-8B-Instruct"""
    
    def __init__(self, model_id="meta-llama/Meta-Llama-3.1-8B-Instruct", seed=42):
        """
        Inicializa o modelo LLaMA-3.1 usando pipeline
        
        Args:
            model_id: ID do modelo no HuggingFace
            seed: seed para reprodutibilidade
        """
        print('='*60)
        print('🤖 INICIALIZANDO LLAMA-3.1-8B-INSTRUCT')
        print('='*60)
        print('✅ Suporte a Tool Calling (Function Calling)')
        
        # Configurar seed
        transformers.set_seed(seed)
        
        # Criar pipeline de geração de texto
        print(f'Carregando modelo {model_id}...')
        print('⚠️  Isso pode demorar (modelo tem 8B parâmetros)')
        
        self.pipeline = transformers.pipeline(
            "text-generation",
            model=model_id,
            model_kwargs={"torch_dtype": torch.bfloat16},
            device_map="auto",
        )
        
        print('✅ LLaMA-3.1-8B-Instruct carregado!')
        print(f'Device: {self.pipeline.device}')
        print('='*60)
    
    def generate_with_tools(self, messages, tools=None, max_tokens=300):
        """
        Gera texto com suporte a tool calling
        
        Args:
            messages: lista de mensagens no formato chat
            tools: lista de ferramentas disponíveis (opcional)
            max_tokens: máximo de tokens a gerar
        
        Returns:
            dict: resposta do modelo incluindo possíveis tool calls
        """
        # Se houver tools, adicionar ao contexto
        if tools:
            # LLaMA-3.1 entende tools no formato OpenAI
            system_msg = next((m for m in messages if m["role"] == "system"), None)
            if system_msg:
                system_msg["content"] += f"\n\nAvailable tools: {json.dumps(tools)}"
        
        outputs = self.pipeline(
            messages,
            max_new_tokens=max_tokens,
        )
        
        return outputs[0]["generated_text"][-1]
    
    def generate_medical_report(self, patient_data, probability, real_outcome=None):
        """
        Gera relatório médico usando LLaMA-3.1-8B-Instruct
        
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
        
        # Definir tools disponíveis (exemplo)
        tools = [
            {
                "name": "calculate_bmi_category",
                "description": "Classifica categoria de IMC",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "bmi": {"type": "number", "description": "Valor do IMC"}
                    }
                }
            },
            {
                "name": "get_glucose_range",
                "description": "Retorna faixa de referência para glicose",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "glucose": {"type": "number", "description": "Valor da glicose em mg/dL"}
                    }
                }
            }
        ]
        
        # Criar prompt como mensagens
        user_content = f"""Generate a medical report for diabetes risk assessment.

Patient Data:
- Glucose: {glucose:.1f} mg/dL
- BMI: {bmi:.1f} kg/m²
- Age: {age:.0f} years
- Blood Pressure: {bp:.1f} mmHg
- AI Diabetes Probability: {probability*100:.1f}%
"""
        
        if real_outcome is not None:
            diagnosis = 'Diabetic' if real_outcome == 1 else 'Non-diabetic'
            user_content += f"- Confirmed Diagnosis: {diagnosis}\n"
        
        user_content += """
Provide a concise clinical analysis including:
1. Risk assessment based on the metrics
2. Key clinical indicators
3. Recommended actions
"""
        
        messages = [
            {
                "role": "system", 
                "content": "You are a medical AI assistant specialized in diabetes diagnosis. Provide clear, professional, and evidence-based medical assessments."
            },
            {
                "role": "user", 
                "content": user_content
            }
        ]
        
        # Gerar relatório (sem tool calling para simplificar)
        outputs = self.pipeline(
            messages,
            max_new_tokens=300,
        )
        
        # Extrair apenas a resposta do assistente (última mensagem)
        generated_text = outputs[0]["generated_text"][-1]["content"]
        
        return generated_text
    
    def generate_analysis(self, context, max_tokens=500, use_tools=False):
        """
        Gera análise geral baseada em contexto
        
        Args:
            context: texto de contexto para análise
            max_tokens: máximo de tokens a gerar
            use_tools: se True, habilita tool calling
        
        Returns:
            str: análise gerada
        """
        messages = [
            {
                "role": "system",
                "content": "You are a medical data scientist specialized in machine learning model analysis. Provide objective, technical, and clinically relevant insights."
            },
            {
                "role": "user",
                "content": context
            }
        ]
        
        # Definir tools para análise estatística (se habilitado)
        tools = None
        if use_tools:
            tools = [
                {
                    "name": "calculate_sensitivity_specificity",
                    "description": "Calcula sensibilidade e especificidade",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "tp": {"type": "integer"},
                            "tn": {"type": "integer"},
                            "fp": {"type": "integer"},
                            "fn": {"type": "integer"}
                        }
                    }
                }
            ]
        
        if use_tools and tools:
            result = self.generate_with_tools(messages, tools, max_tokens)
            
            # Verificar se há tool calls na resposta
            if "tool_calls" in result:
                # Processar tool calls
                for tool_call in result.get("tool_calls", []):
                    if tool_call["type"] == "function":
                        func_name = tool_call["function"]["name"]
                        func_args = tool_call["function"]["arguments"]
                        
                        # Executar função (exemplo)
                        # result_tool = execute_tool(func_name, func_args)
                        
                        # Adicionar resultado às mensagens
                        messages.append({
                            "role": "assistant", 
                            "tool_calls": [{"type": "function", "function": tool_call["function"]}]
                        })
                        # messages.append({"role": "tool", "content": json.dumps(result_tool)})
            
            return result.get("content", "")
        else:
            outputs = self.pipeline(
                messages,
                max_new_tokens=max_tokens,
            )
            
            # Extrair apenas a resposta do assistente
            analysis = outputs[0]["generated_text"][-1]["content"]
            
            return analysis
