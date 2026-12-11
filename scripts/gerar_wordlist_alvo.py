import itertools
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SAIDA_PADRAO = os.path.join(BASE_DIR, "wordlists", "wordlist_gerada_lab.txt")


def gerar_combinacoes(palavras_base, anos, sufixos):
    candidatas = set()

    for palavra in palavras_base:
        base = palavra.strip().lower()
        if not base:
            continue

        candidatas.add(base)
        candidatas.add(base.capitalize())

        for ano in anos:
            candidatas.add(f"{base}{ano}")
            candidatas.add(f"{base.capitalize()}{ano}")
            for sufixo in sufixos:
                candidatas.add(f"{base}{ano}{sufixo}")
                candidatas.add(f"{base.capitalize()}{ano}{sufixo}")

    return sorted(candidatas)


def main():
    print("=== Gerador de Wordlist para Laboratório Autorizado ===")
    entrada_palavras = input(
        "Informe palavras-chave separadas por vírgula (ex: lab,suporte,corp): "
    ).strip()

    if not entrada_palavras:
        print("[AVISO] Nenhuma palavra informada. Encerrando.")
        return

    palavras = [p for p in entrada_palavras.split(",") if p.strip()]
    anos = ["2024", "2025", "2026"]
    sufixos = ["", "!", "@123"]

    lista_final = gerar_combinacoes(palavras, anos, sufixos)

    with open(SAIDA_PADRAO, "w", encoding="utf-8") as arquivo:
        for senha in lista_final:
            arquivo.write(senha + "\n")

    print(f"[OK] {len(lista_final)} entradas salvas em: {SAIDA_PADRAO}")


if __name__ == "__main__":
    main()
