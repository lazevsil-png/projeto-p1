import csv
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

ENTRADA = BASE / "dados" / "casos_teste_intermediario.csv"

SAIDA = (
    BASE / "resultados" / "intermediario"
    / "resultados_convencional.csv"
)


def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())

    return "".join(
        caractere for caractere in texto
        if not unicodedata.combining(caractere)
    )


REGRAS = {
    "CAT01": [
        r"\bmatricula\b",
        r"\brematricula\b",
        r"\binscricao\b"
    ],
    "CAT02": [
        r"\bdeclaracao\b",
        r"\bhistorico\b",
        r"\bcertificado\b",
        r"\bdiploma\b",
        r"\bdocumento\b"
    ],
    "CAT03": [
        r"\bboleto\b",
        r"\bmensalidade\b",
        r"\bpagamento\b",
        r"\bdesconto\b",
        r"\bfinanceir\w*\b"
    ],
    "CAT04": [
        r"\bcalendario\b",
        r"\binicio das aulas\b",
        r"\bferiado\b",
        r"\bprazo\b"
    ],
    "CAT05": [
        r"\bnota\b",
        r"\bmedia\b",
        r"\baprovacao\b",
        r"\brevisao de notas\b"
    ],
    "CAT06": [
        r"\bplataforma\b",
        r"\bsenha\b",
        r"\blogin\b",
        r"\bacesso\b",
        r"\berro tecnico\b"
    ],
    "CAT07": [
        r"\bsecretaria\b",
        r"\bprotocolo\b",
        r"\batendimento administrativo\b"
    ]
}


def classificar(mensagem):
    texto = normalizar(mensagem)

    categorias = []
    evidencias = []

    for categoria, padroes in REGRAS.items():
        for padrao in padroes:
            ocorrencia = re.search(padrao, texto)

            if ocorrencia:
                if categoria not in categorias:
                    categorias.append(categoria)

                evidencias.append(
                    f"{categoria}: {ocorrencia.group()}"
                )

    if not categorias:
        categorias = ["CAT08"]
        evidencias = ["Nenhuma regra acionada"]

    return categorias, evidencias


with ENTRADA.open(
    encoding="utf-8-sig", newline=""
) as arquivo:
    casos = list(
        csv.DictReader(arquivo, delimiter=";")
    )


with SAIDA.open(
    "w", encoding="utf-8-sig", newline=""
) as arquivo:

    escritor = csv.writer(arquivo, delimiter=";")

    escritor.writerow([
        "id",
        "categorias_previstas",
        "evidencias",
        "categorias_esperadas",
        "classificacao_exata"
    ])

    acertos = 0

    for caso in casos:
        previstas, evidencias = classificar(
            caso["mensagem"]
        )

        esperadas = caso[
            "categorias_esperadas"
        ].split("|")

        correto = int(
            set(previstas) == set(esperadas)
        )

        acertos += correto

        escritor.writerow([
            caso["id"],
            "|".join(previstas),
            " / ".join(evidencias),
            "|".join(esperadas),
            correto
        ])

        print(
            f"{caso['id']} | "
            f"Previsto: {'|'.join(previstas)} | "
            f"Esperado: {'|'.join(esperadas)} | "
            f"Acerto: {correto}"
        )

print(f"\nTotal de casos: {len(casos)}")
print(f"Acertos exatos: {acertos}")
print(f"Acuracia: {100 * acertos / len(casos):.2f}%")
print(f"Arquivo gerado: {SAIDA}")
