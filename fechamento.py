from itertools import combinations


def gerar_fechamento_bitmask(
    dezenas: list[int],
    tamanho_aposta: int = 6,
    garantia_acertos: int = 4,
) -> list[tuple[int, ...]]:
    """
    Versão otimizada com bitmasks para cobertura gulosa (greedy set cover).
    Cada alvo (ex.: quadra) é representado por um bit em um inteiro único.
    """
    dezenas_ordenadas = sorted(set(dezenas))
    candidatos = list(combinations(dezenas_ordenadas, tamanho_aposta))
    alvos = list(combinations(dezenas_ordenadas, garantia_acertos))

    # Mapeia cada combinação-alvo (ex.: quadra) para um índice de bit (0..len(alvos)-1)
    indice_alvo = {alvo: idx for idx, alvo in enumerate(alvos)}

    # Bitmask com todos os alvos ainda não cobertos (1 = pendente, 0 = coberto)
    alvos_pendentes = (1 << len(alvos)) - 1

    # Para cada bilhete candidato, monta a bitmask dos alvos que ele cobre
    mascaras_candidatos: list[int] = []
    for bilhete in candidatos:
        mascara = 0
        for sub in combinations(bilhete, garantia_acertos):
            mascara |= 1 << indice_alvo[sub]
        mascaras_candidatos.append(mascara)

    matriz_escolhida: list[tuple[int, ...]] = []

    while alvos_pendentes:
        melhor_idx = -1
        maior_ganho = 0

        for idx, mascara_cand in enumerate(mascaras_candidatos):
            # `.bit_count()` conta quantos alvos pendentes este bilhete cobre
            ganho = (mascara_cand & alvos_pendentes).bit_count()
            if ganho > maior_ganho:
                maior_ganho = ganho
                melhor_idx = idx

        if maior_ganho == 0 or melhor_idx == -1:
            break

        matriz_escolhida.append(candidatos[melhor_idx])
        # Remove os bits cobertos pelo bilhete escolhido
        alvos_pendentes &= ~mascaras_candidatos[melhor_idx]

    return matriz_escolhida


if __name__ == "__main__":
    meus_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    fechamento = gerar_fechamento_bitmask(meus_numeros, tamanho_aposta=6, garantia_acertos=4)

    print(f"Total de jogos na matriz: {len(fechamento)}")
    for idx, jogo in enumerate(fechamento, start=1):
        print(f"Jogo {idx:02d}: {[f'{n:02d}' for n in jogo]}")