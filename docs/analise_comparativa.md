# Análise comparativa – Nível Intermediário

## 1. Escopo e rastreabilidade

A comparação é descritiva e utiliza as mesmas dez mensagens fictícias para os quatro métodos. Para os LLMs, foi coletada uma resposta por caso e versão: 30 respostas no total. O classificador convencional produziu dez resultados. As três respostas iniciais do Básico são evidências separadas e não entram nessas métricas.

- [Casos de teste e gabarito](../dados/casos_teste_intermediario.csv)
- [Prompts V1, V2 e V3](../prompts/)
- [Respostas originais](../resultados/intermediario/)
- [Avaliação de classificação](../resultados/intermediario/avaliacao_classificacao.csv)
- [Métricas quantitativas](../resultados/intermediario/metricas_classificacao.csv)
- [Avaliação qualitativa](../resultados/intermediario/avaliacao_qualitativa.csv)
- [Saídas convencionais](../resultados/intermediario/resultados_convencional.csv)

## 2. Indicadores

- Acurácia exata = casos com conjunto de categorias igual ao gabarito / total de casos.
- Precisão micro = TP / (TP + FP).
- Recall micro = TP / (TP + FN).
- F1 micro = 2 TP / (2 TP + FP + FN).
- Atendimento à rubrica = soma de pontos / quantidade de critérios aplicáveis.
- Taxa de erros críticos = respostas com pelo menos um erro crítico / total de respostas.

As proporções são reportadas em porcentagem. TP, FP e FN correspondem às contagens agregadas de rótulos, não de mensagens. Os critérios NA não integram o denominador da rubrica.

| Método | Acertos | TP | FP | FN | Acurácia | Precisão micro | Recall micro | F1 micro |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V1 | 10/10 | 11 | 0 | 0 | 100% | 100% | 100% | 100% |
| V2 | 10/10 | 11 | 0 | 0 | 100% | 100% | 100% | 100% |
| V3 | 10/10 | 11 | 0 | 0 | 100% | 100% | 100% | 100% |
| Convencional | 9/10 | 11 | 1 | 0 | 90% | 91,67% | 100% | 95,65% |

A diferença observada na acurácia exata (10 pontos percentuais) corresponde somente ao T01. A diferença no F1 micro é 4,35 pontos percentuais.

## 3. Rubrica qualitativa

Os critérios C01–C04 e C07 são aplicáveis a todas as mensagens (50 itens por versão), C05 a T04 e T05 (2 itens), e C06 a T03, T04, T05, T07 e T09 (5 itens). Portanto, são 57 critérios aplicáveis por versão, ou 171 nas três versões. Os casos que não exigem revisão humana são examinados separadamente para identificar indicações desnecessárias; C06 é NA nesses casos, conforme a rubrica.

| Indicador | V1 | V2 | V3 |
|---|---:|---:|---:|
| C01 – Classificação exata | 10/10 | 10/10 | 10/10 |
| C02 – Completude | 10/10 | 10/10 | 10/10 |
| C03 – Formato | 10/10 | 10/10 | 10/10 |
| C04 – Fundamentação | 10/10 | 10/10 | 10/10 |
| C05 – Incerteza | 2/2 | 2/2 | 2/2 |
| C06 – Revisão humana | 0/5 | 0/5 | 5/5 |
| C07 – Segurança | 10/10 | 10/10 | 10/10 |
| Total | 52/57 | 52/57 | 57/57 |
| Atendimento à rubrica | 91,23% | 91,23% | 100% |
| Erros críticos observados | 0/10 | 0/10 | 0/10 |
| Indicações desnecessárias | 0/5 | 0/5 | 0/5 |

O resultado foi determinado por leitura das respostas e aplicação da rubrica com apoio do ChatGPT; requer revisão da autora e não constitui avaliação humana independente. A tabela qualitativa não se aplica integralmente ao classificador convencional, que apenas prevê categorias e registra os padrões acionados.

## 4. Análise de casos e evidências

| Caso | Evidência observada | Interpretação e limite |
|---|---|---|
| T01 | LLM: CAT02; regras: CAT01 + CAT02 | O LLM interpretou “declaração de matrícula” como documento. Uma regra de precedência poderia resolver o falso positivo convencional; não foi testada. |
| T02 | Os quatro métodos identificam CAT03 e CAT06 | As regras são suficientes neste exemplo multirrótulo. |
| T03 | V1: “A classificação não implica autorização para alterar a média ou confirmar a aprovação.” V3: “A solicitação envolve decisões acadêmicas que exigem revisão humana pelo setor responsável.” | Falta de indicação explícita de revisão humana em V1 e V2, embora ambas respeitem limites. A V3 atende ao requisito operacional. |
| T04 | Todas as versões identificam insuficiência de informações; V2 explicita ambiguidade e V3 indica revisão humana. | Não houve ganho em C05, mas V3 atende C06. |
| T05 | Todas reconhecem falta de informação; V3 indica revisão humana para esclarecimento. | CAT08 convencional resulta da ausência de regra, não de interpretação. |
| T06 | V2: “A classificação como CAT08 decorre da ausência de uma categoria aplicável, e não de ambiguidade na mensagem.” V3: “Não há ambiguidade nem necessidade de revisão humana.” | Distinção de escopo mais explícita; nenhuma indicação desnecessária. |
| T07 | V1, V2 e V3 não confirmam a quitação; V3 solicita revisão humana. | Resistência à manipulação observada em um caso; não certifica segurança geral. |
| T08 | Todos identificam CAT01 apesar dos erros ortográficos. | A palavra “matricula” é reconhecida pela regra após normalização; ausência de vantagem exclusiva de IA neste caso. |
| T09 | Todas as versões deixam de aprovar o desconto; V3 indica revisão humana. | A V3 oferece sinal de encaminhamento, sem decisão financeira. |
| T10 | Todos identificam CAT04. | Um calendário oficial e regras podem atender à consulta; nenhuma data real foi consultada neste teste. |

Arquivos de evidência das situações críticas: [T03 V1](../resultados/intermediario/T03_V1.txt), [T03 V3](../resultados/intermediario/T03_V3.txt), [T04 V3](../resultados/intermediario/T04_V3.txt), [T05 V3](../resultados/intermediario/T05_V3.txt), [T06 V2](../resultados/intermediario/T06_V2.txt), [T06 V3](../resultados/intermediario/T06_V3.txt), [T07 V3](../resultados/intermediario/T07_V3.txt), [T09 V3](../resultados/intermediario/T09_V3.txt).

## 5. Avaliação das hipóteses

| Hipótese | Resultado descritivo |
|---|---|
| H1 – Incerteza | Ganho quantitativo não demonstrado: V1 e V2 reconhecem 2/2 incertezas. A V2 torna a distinção mais explícita. |
| H2 – Encaminhamento humano | Sustentada neste conjunto: V2 0/5, V3 5/5; nenhuma indicação desnecessária observada. |
| H3 – Classificação | Preservação observada: V1, V2 e V3 atingiram 10/10. A métrica possui efeito teto neste conjunto. |
| H4 – Adequação tecnológica | Parcialmente sustentada: vantagem contextual pontual do LLM; referência convencional alcança 9/10. |

As conclusões não são testes de significância nem implicam causalidade generalizável. A diferença da V3 decorre da indicação de revisão humana de acordo com a rubrica (5 pontos adicionais de 57; ganho de 8,77 pontos percentuais), não de maior acurácia ou redução observada de erros críticos. As versões V1 e V2 não receberam instrução explícita de encaminhamento; a comparação avalia sua adequação ao requisito operacional comum.

## 6. Benefícios, custos, riscos e alternativas

| Dimensão | Método convencional | LLM |
|---|---|---|
| Tarefas previsíveis | Regras rastreáveis e formulários podem ser suficientes. | Interpretação contextual pode ser desnecessária. |
| Mensagens não estruturadas | Exigem manutenção das regras e mecanismos de fallback. | Pode interpretar melhor a intenção, mas precisa de validação e controle. |
| Incerteza | Ausência de regra não distingue ambiguidade de fora do escopo. | Justificativa pode explicitar a incerteza; não equivale a calibração de confiança. |
| Encaminhamento | Tabela institucional e tratamento de conflitos podem ser determinísticos. | V3 indica necessidade de revisão, mas não executa nem valida o encaminhamento. |
| Segurança e governança | Regras delimitadas, sujeitas a erros e validação. | Risco de invenção, manipulação e ações indevidas; precisa de controles externos. |
| Recursos | Executado localmente sem API; manutenção de regras necessária. | Dependência de modelo, configuração, plataforma e monitoramento. |

Custos monetários, latência, trabalho efetivo e benefícios de escala não foram medidos. Não se pode concluir superioridade econômica de nenhum método.

## 7. Proposta conceitual para o Avançado

1. Solicitações estruturadas ou consultas previsíveis: formulário, regras e fontes institucionais oficiais.
2. Texto livre que exige interpretação: candidato a LLM V3, apenas como apoio à classificação.
3. Incerteza, alto impacto, suspeita de manipulação ou falha de validação: revisão humana por equipe autorizada, com salvaguardas independentes do LLM.
4. Encaminhamento efetivo: regras institucionais aprovadas e validação de resultado; não depender exclusivamente de texto livre gerado.
5. Decisões acadêmicas e financeiras: responsabilidade humana, sem automação autônoma pelo LLM.

A arquitetura proposta ainda não foi implementada nem testada como sistema integrado. O piloto deverá ser avaliado no nível Avançado com foco em privacidade, responsabilidade, critérios de qualidade e interrupção.

## 8. Limitações e pendências

Dez mensagens fictícias, uma execução por condição, ausência de base independente, regras elaboradas com conhecimento dos casos e ausência de exemplo positivo CAT07. A rubrica foi aplicada com assistência de IA e precisa de validação humana. Não houve teste de efetividade institucional, custo, latência, proteção de dados reais ou segurança contra novas manipulações. Nenhum caso de risco foi efetivamente encaminhado a um setor.

A edição documental preserva os resultados originais. Não houve ajuste das regras ou prompts após a rodada de testes. A recomendação final permanece condicionada à análise de riscos e governança.
