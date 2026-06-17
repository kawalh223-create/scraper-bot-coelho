from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv

from scraper.coelho import ScraperCoelho
from ai.openai_cleaner import OpenAICleaner

load_dotenv()

app = FastAPI(
    title="Scraper Bot Coelho",
    description="Bot para scraping de produtos Coelho Papéis de Parede",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Models
class ImportarProdutoRequest(BaseModel):
    url: str
    seletores: Optional[dict] = None
    limpar_com_ia: bool = True


class ProdutoResponse(BaseModel):
    sucesso: bool
    nome: str
    descricao: str
    imagens: list
    preco: str
    destaques: Optional[list] = None
    url_original: str
    erro: Optional[str] = None


# Rotas
@app.get("/")
async def root():
    """Health check"""
    return {
        "status": "online",
        "servico": "Scraper Bot Coelho",
        "versao": "1.0.0",
        "web_ui": "/static/index.html"
    }


@app.post("/api/importar")
async def importar_produto(request: ImportarProdutoRequest):
    """
    Extrai dados de um produto da Coelho Papéis de Parede
    
    - **url**: URL do produto na Coelho
    - **seletores**: (opcional) Dicionário customizado de seletores CSS
    - **limpar_com_ia**: (opcional) Usar OpenAI para limpar descrição (default: True)
    
    Retorna: nome, descrição, imagens, preço e destaques
    """
    
    if not request.url:
        raise HTTPException(status_code=400, detail="URL é obrigatória")
    
    try:
        # 1. Scraping
        scraper = ScraperCoelho(seletores=request.seletores)
        produto_bruto = await scraper.extrair_produto(request.url)
        
        if not produto_bruto.get("sucesso"):
            raise HTTPException(
                status_code=400, 
                detail=f"Erro ao fazer scraping: {produto_bruto.get('erro')}"
            )
        
        # 2. Limpeza com IA (opcional)
        if request.limpar_com_ia and os.getenv("OPENAI_API_KEY"):
            cleaner = OpenAICleaner()
            produto_formatado = await cleaner.formatar_para_nuvemshop(produto_bruto)
            
            return {
                "sucesso": True,
                "nome": produto_formatado["nome"],
                "descricao": produto_formatado["descricao"],
                "imagens": produto_formatado["imagens"],
                "preco": produto_formatado.get("preco", ""),
                "destaques": produto_formatado["destaques"],
                "url_original": request.url
            }
        
        # Sem limpeza de IA
        return {
            "sucesso": True,
            "nome": produto_bruto.get("nome", ""),
            "descricao": produto_bruto.get("descricao", ""),
            "imagens": produto_bruto.get("imagens", []),
            "preco": produto_bruto.get("preco", ""),
            "url_original": request.url
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analisar")
async def analisar_estrutura(request: ImportarProdutoRequest):
    """
    Analisa a estrutura HTML de uma página para descobrir seletores
    Útil para debugar e encontrar os seletores certos
    """
    
    if not request.url:
        raise HTTPException(status_code=400, detail="URL é obrigatória")
    
    try:
        from scraper.analise_dom import analisar_estrutura
        resultado = await analisar_estrutura(request.url)
        return {"url": request.url, "analise": resultado}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health_check():
    """Health check detalhado"""
    return {
        "status": "healthy",
        "openai_configurado": bool(os.getenv("OPENAI_API_KEY")),
        "environment": "production" if os.getenv("ENVIRONMENT") == "prod" else "development"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("ENVIRONMENT") != "prod"
    )
