# 🖼️ Scraper Bot Coelho

Bot inteligente para extrair produtos da Coelho Papéis de Parede e publicar automaticamente na Nuvemshop com descrições limpas por IA.

## 🎯 Funcionalidades

- ✅ Extração automática de produtos (nome, descrição, imagens, preço)
- ✅ Limpeza e formatação de descrições com OpenAI
- ✅ Interface web para colar links
- ✅ API RESTful para integração
- ✅ Suporte a Playwright (JavaScript rendering)
- ✅ Docker ready

## 🏗️ Arquitetura

```
WhatsApp → Evolution API → FastAPI → Playwright → OpenAI → Nuvemshop
                                         ↓
                                    Web Interface
```

## 🚀 Quick Start

### Pré-requisitos

- Python 3.12+
- pip
- (Opcional) Docker

### Instalação Local

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/scraper-bot-coelho.git
cd scraper-bot-coelho
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
python -m playwright install chromium
```

4. **Configure as variáveis de ambiente**
```bash
cp .env.example .env
# Edite o .env com suas chaves de API
```

5. **Rode o servidor**
```bash
python main.py
```

6. **Acesse a interface**
- Web: http://localhost:8000/static/index.html
- API Docs: http://localhost:8000/docs

### Com Docker

```bash
docker-compose up --build
```

## 📖 Como Usar

### 1. Interface Web

1. Abra http://localhost:8000/static/index.html
2. Cole a URL do produto da Coelho
3. Clique em "Extrair Dados do Produto"
4. Veja os dados extraídos
5. Copie ou confirme para publicar

### 2. API REST

**Extrair Produto:**
```bash
curl -X POST "http://localhost:8000/importar" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.coelhopapeisdeparede.com.br/produtos/...",
    "limpar_com_ia": true
  }'
```

**Analisar Estrutura HTML:**
```bash
curl -X POST "http://localhost:8000/analisar" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.coelhopapeisdeparede.com.br/produtos/..."
  }'
```

### 3. Script de Teste

Para descobrir os seletores corretos de um novo site:

```bash
python test_scraper.py
```

## 🔍 Mapear Seletores CSS

Se o bot não conseguir extrair dados, você pode customizar os seletores:

1. **Abra o DevTools** do navegador (F12)
2. **Inspecione os elementos** (nome, descrição, imagens)
3. **Copie os seletores CSS** clicando com botão direito
4. **Use na API** passando o parâmetro `seletores`:

```bash
curl -X POST "http://localhost:8000/importar" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.coelhopapeisdeparede.com.br/produtos/...",
    "seletores": {
      "titulo": "h1.product-title",
      "descricao": ".product-description",
      "imagens": "img.product-image",
      "preco": ".price"
    }
  }'
```

## 📁 Estrutura do Projeto

```
scraper-bot-coelho/
├── scraper/
│   ├── analise_dom.py       # Script para analisar HTML
│   └── coelho.py            # Classe principal do scraper
├── ai/
│   └── openai_cleaner.py    # Limpeza com OpenAI
├── static/
│   └── index.html           # Interface web
├── main.py                  # FastAPI app
├── test_scraper.py          # Script de teste
├── requirements.txt         # Dependências Python
├── Dockerfile               # Container Docker
├── docker-compose.yml       # Orquestração Docker
├── .env.example             # Variáveis de ambiente
└── README.md                # Este arquivo
```

## 🔑 Variáveis de Ambiente

```env
OPENAI_API_KEY=sk-...              # OpenAI API Key
NUVEMSHOP_ACCESS_TOKEN=...         # Token Nuvemshop (futuro)
EVOLUTION_API_URL=http://localhost:3000  # Evolution API URL
EVOLUTION_API_KEY=...              # Evolution API Key
DATABASE_URL=postgresql://...      # Banco de dados (futuro)
```

## 🛠️ Desenvolvimento

### Adicionar suporte para novo site

1. **Crie uma classe scraper** em `scraper/novo_site.py`
2. **Implemente o método** `extrair_produto(url)`
3. **Registre na API** em `main.py`

Exemplo:
```python
# scraper/novo_site.py
class ScraperNovoSite:
    async def extrair_produto(self, url):
        # Sua implementação aqui
        pass
```

### Customizar limpeza de IA

Edite os prompts em `ai/openai_cleaner.py` para mudar como as descrições são processadas.

## 📊 Performance

- **Tempo de extração**: ~2-5 segundos por produto
- **Tempo com IA**: +3-5 segundos (OpenAI)
- **Requisições simultâneas**: Até 10 (ajustável)

## 🐛 Troubleshooting

### Erro: "Chromium not found"
```bash
python -m playwright install chromium
```

### Erro: "OpenAI API key invalid"
- Verifique se a chave está correta em `.env`
- Verifique acesso à API em https://platform.openai.com

### Seletores não funcionam
1. Rode `python test_scraper.py` para analisar o site
2. Inspecione o HTML com DevTools (F12)
3. Passe os seletores customizados na API

## 📝 Roadmap

- [ ] Integração Evolution API (WhatsApp)
- [ ] Integração Nuvemshop API
- [ ] Banco de dados PostgreSQL
- [ ] Sistema de fila (Celery)
- [ ] Webhook para atualizar status
- [ ] Multi-site (configurável)
- [ ] Dashboard de histórico

## 📄 Licença

MIT

## 👤 Autor

Criado para Coelho Papéis de Parede

---

**Precisa de ajuda?** Abra uma issue no repositório! 🎯