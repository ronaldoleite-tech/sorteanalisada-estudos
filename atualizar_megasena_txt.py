# -*- coding: utf-8 -*-
"""
ATUALIZAÇÃO INCREMENTAL DO mega_sena.txt
---------------------------------------------------------------------------
Ao executar este script, ele carrega SOMENTE os concursos faltantes a partir
da API pública da Mega-Sena (https://loteriascaixa-api.herokuapp.com/api/megasena/),
preservando o cabeçalho original e os dados já salvos.
O arquivo NÃO é zerado nem recarregado por completo, evitando excesso de
requisições à API.
---------------------------------------------------------------------------
"""

import json
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_BASE_URL = "https://loteriascaixa-api.herokuapp.com/api/megasena"
CABECALHO = "Concurso\tBola1\tBola2\tBola3\tBola4\tBola5\tBola6"
DELAY_ENTRE_REQUISICOES = 0.25
TIMEOUT_SEGUNDOS = 15


def obter_base_dir() -> Path:
    try:
        return Path(__file__).resolve().parent
    except NameError:
        return Path.cwd()


BASE_DIR = obter_base_dir()
ARQUIVO_TXT = BASE_DIR / "mega_sena.txt"


def buscar_json(url: str, tentativas: int = 3) -> dict | None:
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; EstudoMegaSena/1.0)",
        "Accept": "application/json",
    }
    for tentativa in range(1, tentativas + 1):
        try:
            req = Request(url, headers=headers)
            with urlopen(req, timeout=TIMEOUT_SEGUNDOS) as resp:
                conteudo = resp.read().decode("utf-8")
                return json.loads(conteudo)
        except HTTPError as exc:
            if exc.code == 404:
                return None
            if tentativa == tentativas:
                raise RuntimeError(f"Erro HTTP {exc.code} ao acessar {url}") from exc
            time.sleep(DELAY_ENTRE_REQUISICOES * tentativa * 2)
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            if tentativa == tentativas:
                raise RuntimeError(f"Falha ao consultar {url}: {exc}") from exc
            time.sleep(DELAY_ENTRE_REQUISICOES * tentativa * 2)
    return None


def extrair_concurso_e_dezenas(payload: dict) -> tuple[int, list[int]] | None:
    if not isinstance(payload, dict):
        return None

    numero = payload.get("concurso")
    dezenas_raw = payload.get("dezenas") or payload.get("listaDezenas")

    if numero is None or not isinstance(dezenas_raw, (list, tuple)) or len(dezenas_raw) != 6:
        return None

    try:
        concurso_int = int(numero)
        dezenas_int = sorted(int(d) for d in dezenas_raw)
    except (ValueError, TypeError):
        return None

    if len(set(dezenas_int)) != 6 or any(d < 1 or d > 60 for d in dezenas_int):
        return None

    return concurso_int, dezenas_int


def ler_concursos_existentes(caminho: Path) -> set[int]:
    if not caminho.exists():
        return set()

    concursos: set[int] = set()
    with caminho.open("r", encoding="utf-8") as f:
        for idx, linha in enumerate(f):
            linha_limpa = linha.strip()
            if not linha_limpa:
                continue
            if idx == 0 and linha_limpa.lower().startswith("concurso\t"):
                continue
            partes = linha_limpa.split("\t")
            try:
                concursos.add(int(partes[0].strip()))
            except (ValueError, IndexError):
                continue
    return concursos


def garantir_cabecalho(caminho: Path) -> None:
    if not caminho.exists() or caminho.stat().st_size == 0:
        caminho.write_text(f"{CABECALHO}\n", encoding="utf-8", newline="\n")
        return

    conteudo_atual = caminho.read_text(encoding="utf-8")
    # Normaliza \r\n para \n e remove linhas vazias sobrando no fim
    linhas = [linha.rstrip("\r") for linha in conteudo_atual.split("\n")]
    while linhas and linhas[-1].strip() == "":
        linhas.pop()

    if not linhas:
        caminho.write_text(f"{CABECALHO}\n", encoding="utf-8", newline="\n")
        return

    # Remove eventuais linhas totalmente vazias no meio/fim mantendo o conteúdo válido
    linhas_limpas = [linha for linha in linhas if linha.strip() != ""]
    texto_normalizado = "\n".join(linhas_limpas) + "\n"
    caminho.write_text(texto_normalizado, encoding="utf-8", newline="\n")


def atualizar_mega_sena_txt(caminho: Path = ARQUIVO_TXT) -> None:
    print("AVISO: Este script carrega SOMENTE os concursos faltantes no mega_sena.txt,")
    print("preservando o arquivo existente e evitando recarregamento completo.\n")

    ultimo_payload = buscar_json(f"{API_BASE_URL}/latest")
    ultimo_dado = extrair_concurso_e_dezenas(ultimo_payload or {})
    if not ultimo_dado:
        raise RuntimeError("Não foi possível obter o concurso mais recente da API.")

    ultimo_concurso_api, _ = ultimo_dado
    existentes = ler_concursos_existentes(caminho)

    faltantes = [c for c in range(1, ultimo_concurso_api + 1) if c not in existentes]

    if not faltantes:
        print(f"Arquivo já está atualizado até o concurso {ultimo_concurso_api}.")
        return

    garantir_cabecalho(caminho)

    novos_registros: list[tuple[int, list[int]]] = []
    # Se o /latest já faz parte dos faltantes, reaproveita o payload já baixado
    payloads_cache: dict[int, dict] = {}
    if ultimo_concurso_api in faltantes and isinstance(ultimo_payload, dict):
        payloads_cache[ultimo_concurso_api] = ultimo_payload

    total_faltantes = len(faltantes)
    print(f"Último concurso na API: {ultimo_concurso_api} | Faltantes a buscar: {total_faltantes}")

    for i, conc in enumerate(faltantes, start=1):
        payload = payloads_cache.get(conc)
        if payload is None:
            payload = buscar_json(f"{API_BASE_URL}/{conc}")

        dado = extrair_concurso_e_dezenas(payload or {})
        if dado:
            novos_registros.append(dado)
        else:
            print(f"Aviso: concurso {conc} não retornou dezenas válidas; ignorado por ora.")

        if i % 50 == 0 or i == total_faltantes:
            print(f"Progresso: {i}/{total_faltantes} concursos verificados...")

        if conc != ultimo_concurso_api:
            time.sleep(DELAY_ENTRE_REQUISICOES)

    novos_registros.sort(key=lambda item: item[0])

    if novos_registros:
        with caminho.open("a", encoding="utf-8") as f:
            for conc, bolas in novos_registros:
                linha = f"{conc}\t" + "\t".join(str(b) for b in bolas) + "\n"
                f.write(linha)

    print(
        f"\nConcluído! {len(novos_registros)} novo(s) concurso(s) adicionado(s) em '{caminho.name}'."
    )


if __name__ == "__main__":
    atualizar_mega_sena_txt()