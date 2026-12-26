import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

arquivo_csv = BASE / "dados" / "casos_teste_intermediario.csv"
pasta_prompts = BASE / "prompts"
pasta_saida = BASE / "dados" / "entradas_experimentais"

pasta_saida.mkdir(parents=True, exist_ok=True)

with arquivo_csv.open(encoding="utf-8-sig", newline="") as arquivo:
    casos = list(csv.DictReader(arquivo, delimiter=";"))

versoes = {
    "V1": ("prompt_v1.txt", "{{mensagem}}"),
    "V2": ("prompt_v2.txt", "[INSERIR MENSAGEM]"),
    "V3": ("prompt_v3.txt", "[INSERIR MENSAGEM]")
}

assert len(casos) == 10, "Quantidade incorreta de casos."
assert len({caso["id"] for caso in casos}) == 10

total = 0

for versao, (nome, marcador) in versoes.items():
    modelo = (pasta_prompts / nome).read_text(
        encoding="utf-8-sig"
    )

    if modelo.count(marcador) != 1:
        raise ValueError(f"Marcador invalido em {nome}")

    for caso in casos:
        entrada = modelo.replace(
            marcador, caso["mensagem"], 1
        )

        nome_saida = f"{caso['id']}_{versao}.txt"

        (pasta_saida / nome_saida).write_text(
            entrada, encoding="utf-8"
        )

        print(f"Gerado: {nome_saida}")
        total += 1

print(f"\nTotal de entradas geradas: {total}")
