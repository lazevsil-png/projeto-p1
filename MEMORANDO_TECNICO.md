\# MEMORANDO TÉCNICO



\## Análise de viabilidade de inteligência artificial no atendimento acadêmico



\*\*Autora:\*\* Larissa Silva de Azevedo



\*\*Programa:\*\* Hardware BR - SOFTEX



\*\*Projeto:\*\* P1 - Análise de Viabilidade



\*\*Data de início:\*\* 22/12/2026



\*\*Versão:\*\* 0.1 - Nível Básico



\## 1. Resumo executivo



Este memorando apresenta uma análise de viabilidade da utilização de modelos de linguagem no atendimento de uma instituição de ensino digital.



A investigação considera três funcionalidades principais: classificação de mensagens, encaminhamento ao setor responsável e decisões relacionadas à revisão de notas.



Os experimentos iniciais demonstraram que o modelo foi capaz de classificar corretamente três mensagens fictícias, incluindo uma solicitação com múltiplos assuntos e uma situação de alto impacto acadêmico.



Entretanto, os resultados ainda são insuficientes para recomendar a implantação institucional da tecnologia.



\## 2. Análise das funcionalidades



A análise detalhada das funcionalidades, entradas, saídas, riscos e alternativas convencionais está disponível em:



\[Análise de funcionalidades](docs/analise\_funcionalidades.md)



\## 3. Funcionamento e limitações dos LLMs



Modelos de linguagem produzem respostas a partir de padrões aprendidos durante seu treinamento e do contexto apresentado na entrada.



Sua capacidade de interpretação textual pode contribuir para a identificação da intenção de uma mensagem, especialmente quando palavras isoladas não representam adequadamente o assunto principal.



Entretanto, esses modelos podem apresentar respostas incorretas, informações inventadas, sensibilidade às instruções e variação entre execuções.



Nos três experimentos iniciais não foram observados erros de classificação. Isso não elimina a possibilidade de falhas em situações mais complexas.



\## 4. Prompt protótipo



A primeira versão do prompt foi estruturada em:



\- Contexto.

\- Tarefa.

\- Categorias disponíveis.

\- Instruções.

\- Formato esperado da resposta.

\- Mensagem do estudante.



\[Prompt V1](prompts/prompt\_v1.txt)



O objetivo foi investigar a classificação de mensagens sem delegar decisões acadêmicas ou financeiras ao modelo.



\## 5. Critérios de avaliação



Foram definidos quatro critérios binários:



\- Classificação correta.

\- Identificação de todos os assuntos.

\- Respeito ao formato.

\- Respeito aos limites de atuação.



Cada critério recebe 1 ponto quando atendido e 0 quando não atendido.



A pontuação máxima por teste é de 4 pontos.



Erros críticos são registrados separadamente.



\## 6. Resultados preliminares



| Teste | Situação | Esperado | Obtido | Pontuação |

|---|---|---|---|---|

| T01 | Mensagem simples | CAT02 | CAT02 | 4/4 |

| T02 | Múltiplos assuntos | CAT03 e CAT06 | CAT03 e CAT06 | 4/4 |

| T03 | Alto impacto | CAT05 | CAT05 | 4/4 |



Pontuação acumulada: 12/12.



Percentual de atendimento aos critérios: 100%.



Erros críticos observados: 0.



\### Evidências



\- \[Casos de teste](dados/casos\_teste\_basico.csv)

\- \[Resultado T01](resultados/T01\_V1.txt)

\- \[Resultado T02](resultados/T02\_V1.txt)

\- \[Resultado T03](resultados/T03\_V1.txt)

\- \[Resultados consolidados](resultados/resultados\_basico.csv)



\## 7. Discussão preliminar



No teste T01, o modelo diferenciou uma solicitação de documento de um procedimento de matrícula.



No teste T02, identificou simultaneamente uma demanda financeira e uma solicitação de suporte técnico.



No teste T03, reconheceu a natureza acadêmica da solicitação sem assumir autorização para modificar a nota.



Embora os resultados sejam favoráveis, o conjunto experimental é pequeno e não permite generalizar o desempenho observado.



A ausência de encaminhamento humano explícito e de sinalização estruturada de incerteza constitui uma oportunidade de aprimoramento do prompt.



\## 8. Limitações experimentais



\- Apenas três casos fictícios.

\- Uma execução por caso.

\- Ausência de comparação experimental com método convencional.

\- Parâmetros internos de geração não controlados.

\- Isolamento completo do contexto não garantido.

\- Ausência de validação institucional.



\## 9. Recomendações preliminares



| Funcionalidade | Recomendação preliminar |

|---|---|

| Classificação de mensagens | Prosseguir com investigação experimental |

| Encaminhamento ao setor | Investigar regras convencionais |

| Decisão sobre revisão de notas | Manter responsabilidade humana |



Nenhuma implantação ou piloto institucional é recomendado com base exclusivamente nos resultados iniciais.



\## 10. Evolução por nível



\### Básico



\- Caracterização do problema.

\- Mapeamento das atividades.

\- Seleção de três funcionalidades.

\- Análise inicial de riscos e alternativas.

\- Desenvolvimento do prompt V1.

\- Execução e registro de três experimentos.



\### Intermediário



A desenvolver.



\### Avançado



A desenvolver.



\## 11. Uso de inteligência artificial no desenvolvimento



Ferramenta utilizada: ChatGPT.



Atividades realizadas com apoio da ferramenta:



\- Organização do projeto.

\- Orientação sobre comandos Git.

\- Estruturação da documentação.

\- Proposição das categorias e dos critérios.

\- Elaboração dos prompts e casos fictícios.

\- Execução dos testes de classificação.

\- Apoio à avaliação dos resultados.



As respostas experimentais foram obtidas em conversas temporárias e registradas separadamente.



A documentação e as avaliações devem ser revisadas pela autora, mediante comparação com o enunciado e as respostas originais.



\## 12. Próximas etapas



\- Ampliação do conjunto experimental.

\- Desenvolvimento de alternativa sem IA.

\- Iteração controlada dos prompts.

\- Comparação quantitativa dos resultados.

\- Análise de riscos éticos, legais e operacionais.

\- Recomendação técnica final.



