# Plano de Extração — Brasil API (Bancos + Feriados)

## Objetivo

Extrair dois conjuntos de dados públicos da Brasil API e salvar os resultados localmente
em arquivos JSON, seguindo boas práticas de engenharia de dados.

---

## Dados a Extrair

| # | Endpoint | Descrição | Formato |
|---|----------|-----------|---------|
| 1 | `GET /banks/v1` | Lista de todos os bancos do Brasil | JSON array |
| 2 | `GET /feriados/v1/{ano}` | Feriados nacionais do ano configurado | JSON array |

---

## Fluxo de Execução

```
Início
  │
  ├─► Carregar variáveis de ambiente (.env)
  │     └─ OUTPUT_DIR, TARGET_YEAR
  │
  ├─► Criar diretório de output (se não existir)
  │
  ├─► [Extração 1] Bancos
  │     ├─ GET https://brasilapi.com.br/api/banks/v1
  │     ├─ Validar status HTTP (200 esperado)
  │     ├─ Filtrar bancos sem código (opcional)
  │     ├─ Montar payload com metadados
  │     └─ Salvar em output/banks.json
  │
  ├─► [Extração 2] Feriados
  │     ├─ GET https://brasilapi.com.br/api/feriados/v1/{TARGET_YEAR}
  │     ├─ Validar status HTTP (200 esperado)
  │     ├─ Montar payload com metadados
  │     └─ Salvar em output/feriados.json
  │
  └─► Log de conclusão com totais extraídos
      Fim
```

---

## Estrutura do JSON de Saída

Cada arquivo JSON terá a seguinte estrutura padronizada:

```json
{
  "extracted_at": "2026-03-13T10:00:00",
  "source": "https://brasilapi.com.br",
  "total_records": 250,
  "data": [ ... ]
}
```

---

## Normalização / Transformações

### Bancos
- Filtrar registros onde `code` é `null` (bancos sem código COMPE, sem relevância para a maioria dos casos)
- Renomear campo `fullName` → `nome_completo` para padronização em PT-BR

### Feriados
- Nenhuma transformação necessária — dados já chegam limpos e tipados

---

## Tratamento de Erros

| Cenário | Comportamento |
|---------|--------------|
| Status HTTP != 200 | Log de erro + encerrar extração com `sys.exit(1)` |
| Timeout da requisição | Log de erro + encerrar extração |
| Erro ao salvar JSON | Log de erro com caminho do arquivo |

---

## Variáveis de Ambiente (.env)

```env
OUTPUT_DIR=output
TARGET_YEAR=2026
```

---

## Dependências

```
requests==2.31.0
python-dotenv==1.0.0
```

---

## Entregáveis

- [ ] `contexto_brasilapi.md` — documentação e boas práticas
- [ ] `plano_extracao.md` — este arquivo
- [ ] `extract_brasilapi.py` — script Python funcional
- [ ] `output/banks.json` — gerado ao rodar o script
- [ ] `output/feriados.json` — gerado ao rodar o script
