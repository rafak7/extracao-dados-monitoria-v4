# Contexto de Extração — Brasil API

## Sobre a API

A **Brasil API** (`https://brasilapi.com.br`) é uma API pública, open source e sem autenticação,
mantida pela comunidade brasileira. Centraliza dados públicos como CEP, CNPJ, bancos, feriados,
câmbio, FIPE e mais, com baixíssima latência.

**Base URL:** `https://brasilapi.com.br/api`
**Autenticação:** Não requerida
**Formato de resposta:** JSON
**CORS:** Habilitado

---

## Endpoints Utilizados

### Bancos
```
GET https://brasilapi.com.br/api/banks/v1
```
Retorna todos os bancos registrados no Brasil (ISPB, código, nome, nome completo).

**Exemplo de resposta:**
```json
[
  {
    "ispb": "00000000",
    "name": "BCO DO BRASIL S.A.",
    "code": 1,
    "fullName": "Banco do Brasil S.A."
  }
]
```

### Feriados Nacionais
```
GET https://brasilapi.com.br/api/feriados/v1/{ano}
```
Retorna todos os feriados nacionais de um determinado ano.

**Exemplo de resposta:**
```json
[
  {
    "date": "2026-01-01",
    "name": "Confraternização Mundial",
    "type": "national"
  }
]
```

---

## Boas Práticas de Extração

### 1. Rate Limit
- A Brasil API é um serviço gratuito e comunitário. **Não realizar loops abusivos** (ex: varrer todos os CEPs).
- Respeitar um volume compatível com uso humano/real.
- Adicionar `time.sleep()` entre requisições em lote quando necessário.

### 2. Tratamento de Erros HTTP
- `200 OK` → sucesso
- `404 Not Found` → recurso não encontrado
- `500 Internal Server Error` → erro no servidor da API
- Sempre verificar `response.status_code` antes de processar o JSON.

### 3. Timeout
- Definir timeout nas requisições para evitar que o script trave indefinidamente.
- Recomendado: `timeout=10` (segundos).

### 4. Logs de Console
- Logar início e fim da extração.
- Logar quantidade de registros extraídos.
- Logar erros com mensagem descritiva.

### 5. Saída em JSON
- Salvar o resultado em arquivo `.json` com encoding `utf-8`.
- Usar `json.dump()` com `ensure_ascii=False` para preservar acentos.
- Incluir metadados (data/hora de extração, total de registros).

### 6. Variáveis de Ambiente
- Mesmo que esta API não exija autenticação, manter o padrão de usar `.env` para qualquer
  configuração (ex: `OUTPUT_PATH`, `TARGET_YEAR`), facilitando a conversão futura para YAML/Kestra.

---

## Dependências Python

```
requests==2.31.0
python-dotenv==1.0.0
```

---

## Estrutura de Arquivos Recomendada

```
/
├── .env                  # Variáveis de ambiente
├── extract_brasilapi.py  # Script principal de extração
├── output/
│   ├── banks.json        # Resultado: bancos
│   └── feriados.json     # Resultado: feriados
└── contexto_brasilapi.md # Este arquivo
```
