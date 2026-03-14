"""
Extração de dados da Brasil API
Endpoints: /banks/v1 e /feriados/v1/{ano}

Entregável da tarefa - Monitoria Eng. Dados
"""

import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Configuração
# ---------------------------------------------------------------------------

load_dotenv()

OUTPUT_DIR = os.getenv("OUTPUT_DIR", "output")
TARGET_YEAR = os.getenv("TARGET_YEAR", "2026")
BASE_URL = "https://brasilapi.com.br/api"
REQUEST_TIMEOUT = 10  # segundos

# ---------------------------------------------------------------------------
# Logger
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def criar_diretorio(path: str) -> None:
    """Cria o diretório de output se não existir."""
    Path(path).mkdir(parents=True, exist_ok=True)
    log.info(f"Diretório de output: '{path}'")


def fazer_requisicao(url: str) -> list:
    """
    Realiza uma requisição GET e retorna o JSON como lista.
    Encerra o script em caso de erro HTTP ou timeout.
    """
    log.info(f"Requisitando: {url}")
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        log.error(f"Timeout ao acessar: {url}")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        log.error(f"Erro HTTP {response.status_code} em: {url} — {e}")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        log.error(f"Erro de conexão: {e}")
        sys.exit(1)


def salvar_json(dados: dict, caminho: str) -> None:
    """Salva um dicionário em arquivo JSON com encoding UTF-8."""
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        log.info(f"Arquivo salvo: '{caminho}' ({dados['total_records']} registros)")
    except OSError as e:
        log.error(f"Erro ao salvar '{caminho}': {e}")
        sys.exit(1)


def montar_payload(data: list, source_url: str) -> dict:
    """Monta o envelope JSON padrão com metadados."""
    return {
        "extracted_at": datetime.now().isoformat(timespec="seconds"),
        "source": source_url,
        "total_records": len(data),
        "data": data,
    }


# ---------------------------------------------------------------------------
# Extrações
# ---------------------------------------------------------------------------


def extrair_bancos(output_dir: str) -> None:
    """Extrai lista de bancos e salva em banks.json."""
    url = f"{BASE_URL}/banks/v1"
    raw = fazer_requisicao(url)

    # Normalização: filtrar bancos sem código COMPE e renomear campo
    bancos_normalizados = [
        {
            "ispb": banco.get("ispb"),
            "codigo": banco.get("code"),
            "nome": banco.get("name"),
            "nome_completo": banco.get("fullName"),
        }
        for banco in raw
        if banco.get("code") is not None
    ]

    payload = montar_payload(bancos_normalizados, url)
    salvar_json(payload, os.path.join(output_dir, "banks.json"))


def extrair_feriados(output_dir: str, ano: str) -> None:
    """Extrai feriados nacionais do ano informado e salva em feriados.json."""
    url = f"{BASE_URL}/feriados/v1/{ano}"
    raw = fazer_requisicao(url)

    payload = montar_payload(raw, url)
    salvar_json(payload, os.path.join(output_dir, "feriados.json"))


# ---------------------------------------------------------------------------
# Orquestração principal
# ---------------------------------------------------------------------------


def main() -> None:
    log.info("=" * 50)
    log.info("Iniciando extração — Brasil API")
    log.info("=" * 50)

    criar_diretorio(OUTPUT_DIR)

    extrair_bancos(OUTPUT_DIR)
    extrair_feriados(OUTPUT_DIR, TARGET_YEAR)

    log.info("=" * 50)
    log.info("Extração concluída com sucesso!")
    log.info("=" * 50)


if __name__ == "__main__":
    main()
