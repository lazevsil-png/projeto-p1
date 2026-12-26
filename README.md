# P1 — Análise de viabilidade de IA no atendimento acadêmico

**Larissa Silva de Azevedo** · Hardware BR / SOFTEX · Sistemas Agentes

## Objetivo

Avaliar se modelos de linguagem podem auxiliar o atendimento de uma instituição de ensino digital, comparando benefícios, riscos e limitações com alternativas convencionais. O projeto investiga classificação de mensagens, encaminhamento ao setor responsável e decisões relacionadas à revisão de notas. Não se trata da implementação de um sistema de atendimento.

## Resultados

No nível Básico, foram classificados corretamente três casos fictícios (12/12 pontos na rubrica inicial). No Intermediário, dez mensagens foram avaliadas com três versões do prompt e um método convencional por regras.

| Método | Acurácia exata | F1 micro | Revisão humana necessária |
|---|---:|---:|---:|
| V1 | 100% | 100% | 0/5 |
| V2 | 100% | 100% | 0/5 |
| V3 | 100% | 100% | 5/5 |
| Convencional | 90% | 95,65% | Não avaliado |

A V3 preservou a classificação e melhorou a indicação de revisão humana. As regras convencionais também apresentaram bom desempenho. Os resultados são exploratórios, baseados em dez mensagens fictícias, e não validam implantação institucional. A rubrica qualitativa foi aplicada com apoio de IA e requer revisão humana da autora.

## Recomendação técnica

| Funcionalidade | Decisão |
|---|---|
| Classificação de mensagens | Investigar IA com revisão humana; sem implantação atual |
| Encaminhamento ao setor responsável | Usar solução convencional baseada em regras validadas |
| Decisões sobre revisão de notas | Não implementar decisão autônoma por IA |

Propõe-se somente uma simulação interna supervisionada com dados sintéticos inéditos. Não foram implementados controles operacionais nem executado piloto institucional. Qualquer expansão depende de validação independente, proteção de dados, segurança e benefício mensurável frente a alternativas.

## Documentação

- [Memorando técnico](MEMORANDO_TECNICO.md)
- [Análise das funcionalidades](docs/analise_funcionalidades.md)
- [Planejamento experimental](docs/planejamento_intermediario.md)
- [Critérios de avaliação](docs/criterios_avaliacao.md)
- [Hipóteses experimentais](docs/hipoteses_intermediario.md)
- [Análise comparativa](docs/analise_comparativa.md)
- [Riscos e LGPD](docs/riscos_lgpd.md)
- [Governança](docs/governanca.md)
- [Proposta de piloto](docs/proposta_piloto.md)
- [Recomendação final](docs/recomendacao_final.md)

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| [docs/](docs/) | Documentação técnica e análise |
| [prompts/](prompts/) | Prompts V1, V2 e V3 |
| [dados/](dados/) | Casos fictícios, gabarito e entradas experimentais |
| [scripts/](scripts/) | Geração das entradas, método convencional e métricas |
| [resultados/](resultados/) | Evidências do Básico e do Intermediário |

## Reprodução

Ferramentas: ChatGPT (GPT-6.2, modo Instantânea, conforme a interface), Python 3.13, Git/GitHub, CMD e Bloco de Notas.

Na raiz do repositório, execute:

```cmd
python scripts\gerar_prompts.py
python scripts\classificador_convencional.py
python scripts\avaliar_classificacao.py
```

O primeiro comando gera as 30 entradas a partir dos prompts e da base [casos_teste_intermediario.csv](dados/casos_teste_intermediario.csv). Para reproduzir a coleta do LLM, envie cada entrada em uma nova conversa temporária, com o mesmo modelo e modo, sem enviar o gabarito; preserve a resposta original. Para uma nova rodada, registre as respostas em uma cópia do projeto, sem sobrescrever as evidências publicadas.

O segundo comando executa o classificador determinístico. O terceiro calcula as métricas usando as respostas e o gabarito, registrando os resultados em CSV. A avaliação qualitativa não é gerada automaticamente pelo script: utiliza a rubrica e a conferência das respostas.

- [Respostas experimentais e resultados](resultados/intermediario/)
- [Métricas de classificação](resultados/intermediario/metricas_classificacao.csv)
- [Avaliação qualitativa](resultados/intermediario/avaliacao_qualitativa.csv)

As respostas do LLM podem variar; a reprodução está sujeita à disponibilidade do modelo e às configurações da plataforma.

## Evolução

- [x] Nível Básico — [p1-basico](https://github.com/lazevsil-png/projeto-p1/tree/p1-basico)
- [x] Nível Intermediário — [p1-intermediario](https://github.com/lazevsil-png/projeto-p1/tree/p1-intermediario)
- [ ] Nível Avançado — documentação técnica consolidada; revisão final e tag p1-avancado pendentes.

## Vídeo de apresentação

Link a inserir após a gravação e publicação não listada no YouTube. A entrega final inclui o vídeo e a versão correspondente do repositório.
