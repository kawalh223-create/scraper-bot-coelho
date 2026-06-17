import asyncio
import json
from playwright.async_api import async_playwright


async def analisar_estrutura(url: str):
    """
    Script para inspecionar a estrutura HTML e encontrar os seletores corretos
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
        except Exception as e:
            print(f"Erro ao acessar página: {e}")
            await browser.close()
            return {"erro": str(e)}
        
        estrutura = {}
        
        # Nome/Título
        seletores_titulo = [
            "h1",
            ".product-title",
            ".product-name",
            "[data-testid='product-title']",
            ".titulo-produto",
            "h1.product-title",
            ".nome-produto",
            "[class*='title']"
        ]
        
        for sel in seletores_titulo:
            try:
                titulo = await page.locator(sel).first.inner_text()
                if titulo and len(titulo) > 3:
                    estrutura["titulo"] = {"seletor": sel, "valor": titulo.strip()}
                    break
            except:
                pass
        
        # Descrição
        seletores_descricao = [
            ".product-description",
            "[data-testid='product-description']",
            ".descricao-produto",
            ".description",
            "div.description",
            ".conteudo-produto",
            "[class*='description']"
        ]
        
        for sel in seletores_descricao:
            try:
                descricao = await page.locator(sel).first.inner_text()
                if descricao and len(descricao) > 10:
                    estrutura["descricao"] = {
                        "seletor": sel, 
                        "valor": descricao.strip()[:300],
                        "tamanho_total": len(descricao.strip())
                    }
                    break
            except:
                pass
        
        # Imagens
        seletores_imagens = [
            "img.product-image",
            ".product-images img",
            ".gallery img",
            "[data-testid='product-image']",
            ".imagem-produto img",
            ".product-photo img",
            "[class*='image'] img"
        ]
        
        for sel in seletores_imagens:
            try:
                imagens_locators = await page.locator(sel).all()
                if imagens_locators:
                    imagens = []
                    for img in imagens_locators[:10]:
                        src = await img.get_attribute("src")
                        if src and ("http" in src or src.startswith("/")):
                            imagens.append(src)
                    if imagens:
                        estrutura["imagens"] = {
                            "seletor": sel, 
                            "encontradas": len(imagens), 
                            "amostra": imagens[:3]
                        }
                        break
            except:
                pass
        
        # Preço
        seletores_preco = [
            ".price",
            ".product-price",
            "[data-testid='product-price']",
            ".preco",
            ".valor",
            ".product-valor",
            "[class*='price']"
        ]
        
        for sel in seletores_preco:
            try:
                preco = await page.locator(sel).first.inner_text()
                if preco:
                    estrutura["preco"] = {"seletor": sel, "valor": preco.strip()}
                    break
            except:
                pass
        
        print("\n" + "="*60)
        print("✅ ANÁLISE DE ESTRUTURA HTML CONCLUÍDA")
        print("="*60)
        print(json.dumps(estrutura, indent=2, ensure_ascii=False))
        print("="*60 + "\n")
        
        await browser.close()
        return estrutura
