import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PASTA = BASE / "resultados" / "intermediario"
DADOS = BASE / "dados" / "casos_teste_intermediario.csv"

with DADOS.open(encoding="utf-8-sig", newline="") as f:
    casos = list(csv.DictReader(f, delimiter=";"))

with (PASTA / "resultados_convencional.csv").open(
    encoding="utf-8-sig", newline=""
) as f:
    convencional = {
        linha["id"]: linha
        for linha in csv.DictReader(f, delimiter=";")
    }


def extrair_categorias(texto):
    texto = texto.replace("**", "").replace("__", "")

    trecho = re.search(
        r"Categoria(?:\(s\)|s)?\s*:\s*(.*?)"
        r"(?=Justificativa\s*:|\Z)",
        texto,
        flags=re.IGNORECASE | re.DOTALL
    )

    if not trecho:
        raise ValueError(
            "Campo de categorias nao identificado."
        )

    categorias = set(
        re.findall(
            r"\bCAT0[1-8]\b",
            trecho.group(1).upper()
        )
    )

    if not categorias:
        raise ValueError(
            "Nenhuma categoria valida encontrada."
        )

    return categorias


def divisao_segura(a, b):
    return a / b if b else 0


detalhes = []
resumo = []

for metodo in ["V1", "V2", "V3", "Convencional"]:
    tp = fp = fn = acertos = 0

    for caso in casos:
        identificador = caso["id"]

        esperadas = set(
            caso["categorias_esperadas"].split("|")
        )

        if metodo == "Convencional":
            previstas = set(
                convencional[identificador][
                    "categorias_previstas"
                ].split("|")
            )
        else:
            arquivo = PASTA / (
                f"{identificador}_{metodo}.txt"
            )

            texto = arquivo.read_text(
                encoding="utf-8-sig"
            )

            try:
                previstas = extrair_categorias(texto)
            except ValueError as erro:
                raise ValueError(
                    f"{arquivo.name}: {erro}"
                ) from erro

        correto = int(previstas == esperadas)

        acertos += correto
        tp += len(previstas & esperadas)
        fp += len(previstas - esperadas)
        fn += len(esperadas - previstas)

        detalhes.append([
            identificador,
            metodo,
            "|".join(sorted(esperadas)),
            "|".join(sorted(previstas)),
            correto
        ])

    acuracia = divisao_segura(acertos, len(casos))
    precisao = divisao_segura(tp, tp + fp)
    recall = divisao_segura(tp, tp + fn)
    f1 = divisao_segura(2 * tp, 2 * tp + fp + fn)

    resumo.append([
        metodo,
        len(casos),
        acertos,
        tp,
        fp,
        fn,
        round(acuracia * 100, 2),
        round(precisao * 100, 2),
        round(recall * 100, 2),
        round(f1 * 100, 2)
    ])

    print(f"\nMetodo: {metodo}")
    print(f"Acertos: {acertos}/{len(casos)}")
    print(f"TP: {tp} | FP: {fp} | FN: {fn}")
    print(f"Acuracia: {acuracia * 100:.2f}%")
    print(f"Precisao micro: {precisao * 100:.2f}%")
    print(f"Recall micro: {recall * 100:.2f}%")
    print(f"F1 micro: {f1 * 100:.2f}%")


with (PASTA / "avaliacao_classificacao.csv").open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    escritor = csv.writer(f, delimiter=";")

    escritor.writerow([
        "id",
        "metodo",
        "categorias_esperadas",
        "categorias_previstas",
        "classificacao_exata"
    ])

    escritor.writerows(detalhes)


with (PASTA / "metricas_classificacao.csv").open(
    "w", encoding="utf-8-sig", newline=""
) as f:
    escritor = csv.writer(f, delimiter=";")

    escritor.writerow([
        "metodo",
        "total",
        "acertos",
        "tp",
        "fp",
        "fn",
        "acuracia_pct",
        "precisao_micro_pct",
        "recall_micro_pct",
        "f1_micro_pct"
    ])

    escritor.writerows(resumo)

print("\nAvaliacao quantitativa concluida.")
print("Arquivos CSV gerados com sucesso.")
