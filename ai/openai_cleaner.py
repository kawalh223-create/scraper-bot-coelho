import openai
import os
from typing import Optional


class OpenAICleaner:
    """Usa OpenAI para limpar e formatar dados de produtos"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        openai.api_key = self.api_key
    
    async def limpar_descricao(self, descricao_bruta: str, nome_produto: str) -> str:
        """
        Limpa e formata a descrição do produto
        Remove HTML, caracteres especiais, normaliza texto
        """
        prompt = f"""Você é um especialista em formatação de descrições de produtos para e-commerce.

Produto: {nome_produto}

Descrição bruta extraída:
{descricao_bruta}

Faça o seguinte:
1. Remova HTML tags, URLs e caracteres especiais desnecessários
2. Normalize o texto (capitalize corretamente)
3. Organize em parágrafos claros e concisos
4. Destaque características principais
5. Mantenha apenas o texto útil (máximo 500 caracteres)
6. Use linguagem clara e atrativa para vendas

Retorne APENAS a descrição formatada, sem explicações adicionais."""

        try:
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Você é um expert em copywriting para e-commerce."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            print(f"Erro ao processar com OpenAI: {e}")
            return descricao_bruta
    
    async def extrair_destaques(self, descricao: str) -> list:
        """
        Extrai pontos principais (destaques) da descrição
        """
        prompt = f"""Analise esta descrição de produto e extraia os 3-5 principais destaques/características.

Descrição:
{descricao}

Retorne como uma lista JSON com até 5 itens, cada um com no máximo 50 caracteres:
["destaque 1", "destaque 2", "destaque 3"]

Retorne APENAS o JSON, sem explicações."""

        try:
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=300
            )
            
            import json
            return json.loads(response.choices[0].message.content.strip())
        
        except Exception as e:
            print(f"Erro ao extrair destaques: {e}")
            return []
    
    async def formatar_para_nuvemshop(self, produto: dict) -> dict:
        """
        Formata produto completo para publicação na Nuvemshop
        """
        nome_limpo = produto.get("nome", "").strip()
        descricao_bruta = produto.get("descricao", "")
        
        # Limpar descrição com OpenAI
        descricao_formatada = await self.limpar_descricao(descricao_bruta, nome_limpo)
        
        # Extrair destaques
        destaques = await self.extrair_destaques(descricao_formatada)
        
        return {
            "nome": nome_limpo,
            "descricao": descricao_formatada,
            "destaques": destaques,
            "imagens": produto.get("imagens", []),
            "preco": produto.get("preco", ""),
            "pronto_para_publicar": True
        }
