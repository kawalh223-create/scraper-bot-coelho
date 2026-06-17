import asyncio
import sys
from scraper.analise_dom import analisar_estrutura


async def test_product():
    """
    Script para testar o scraper e descobrir os seletores corretos
    """
    
    # URL de teste
    url = "https://www.coelhopapeisdeparede.com.br/produtos/papel-de-parede-infantil-lullaby-240-2-faixa/"
    
    print("\n" + "="*60)
    print("🔍 ANALISANDO ESTRUTURA HTML DO PRODUTO")
    print("="*60)
    print(f"URL: {url}\n")
    
    await analisar_estrutura(url)
    
    print("\n" + "="*60)
    print("✅ ANÁLISE CONCLUÍDA")
    print("="*60)
    print("\nCopie os seletores encontrados para o arquivo config.json")
    print("ou use-os na chamada da API /importar\n")


if __name__ == "__main__":
    asyncio.run(test_product())
