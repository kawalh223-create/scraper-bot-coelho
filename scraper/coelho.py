from playwright.async_api import async_playwright
import re
from typing import Optional


class ScraperCoelho:
    """Scraper para Coelho Papéis de Parede com seletores dinâmicos"""
    
    def __init__(self, seletores: dict = None):
        """
        Inicializa com seletores customizados ou padrões
        
        seletores esperado:
        {
            "titulo": "h1",
            "descricao": ".product-description",
            "imagens": "img.product-image",
            "preco": ".price"
        }
        """
        self.seletores = seletores or self._seletores_padrao()
    
    @staticmethod
    def _seletores_padrao():
        """Seletores padrão para tentar automaticamente"""
        return {
            "titulo": "h1",
            "descricao": ".product-description",
            "imagens": "img.product-image",
            "preco": ".price"
        }
    
    async def extrair_produto(self, url: str) -> dict:
        """
        Extrai nome, descrição, imagens e preço de um produto
        """
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            try:
                await page.goto(url, wait_until="networkidle", timeout=30000)
                
                # Extrair dados
                nome = await self._extrair_texto(page, self.seletores["titulo"])
                descricao = await self._extrair_texto(page, self.seletores["descricao"])
                imagens = await self._extrair_imagens(page, self.seletores["imagens"])
                preco = await self._extrair_texto(page, self.seletores["preco"])
                
                # Limpar URL relativas
                imagens = [self._fix_url(img, url) for img in imagens]
                
                return {
                    "sucesso": True,
                    "nome": nome,
                    "descricao": descricao,
                    "imagens": imagens,
                    "preco": preco,
                    "url_original": url
                }
                
            except Exception as e:
                return {
                    "sucesso": False,
                    "erro": str(e),
                    "url_original": url
                }
            
            finally:
                await browser.close()
    
    @staticmethod
    async def _extrair_texto(page, seletor: str) -> str:
        """Extrai texto de um elemento"""
        try:
            texto = await page.locator(seletor).first.inner_text()
            return texto.strip() if texto else ""
        except:
            return ""
    
    @staticmethod
    async def _extrair_imagens(page, seletor: str) -> list:
        """Extrai lista de URLs de imagens"""
        try:
            imagens_locators = await page.locator(seletor).all()
            imagens = []
            
            for img in imagens_locators:
                src = await img.get_attribute("src")
                if src and src.strip():
                    imagens.append(src.strip())
            
            return imagens
        except:
            return []
    
    @staticmethod
    def _fix_url(url: str, base_url: str) -> str:
        """Converte URLs relativas em absolutas"""
        if url.startswith("http"):
            return url
        
        if url.startswith("//"):
            return "https:" + url
        
        # Extrair domínio da URL base
        from urllib.parse import urljoin
        return urljoin(base_url, url)
