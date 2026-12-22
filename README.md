\# P1 - Análise de Viabilidade de Inteligência Artificial



\## Identificação



\- Autora: Larissa Silva de Azevedo

\- Programa: Hardware BR - SOFTEX

\- Curso: Sistemas Agentes

\- Projeto: P1 - Análise de Viabilidade



\## Contexto



Uma instituição de ensino digital recebe milhares de mensagens mensais de estudantes relacionadas a questões acadêmicas, financeiras e administrativas.



O projeto investiga a viabilidade da utilização de modelos de linguagem (LLMs) para auxiliar no atendimento acadêmico.



\## Objetivo



Avaliar os benefícios, limitações e riscos da utilização de inteligência artificial no atendimento acadêmico, comparando seu desempenho com alternativas convencionais.



\## Funcionalidades investigadas



1\. Classificação de mensagens por assunto.

2\. Encaminhamento ao setor responsável.

3\. Decisões relacionadas à revisão de notas.



\## Metodologia



\- Análise das funcionalidades.

\- Desenvolvimento e iteração de prompts.

\- Testes com mensagens fictícias.

\- Comparação entre soluções com e sem IA.

\- Avaliação de desempenho e limitações.

\- Análise de riscos éticos, operacionais e LGPD.

\- Elaboração de recomendação técnica.



\## Estrutura do repositório



\- docs/: documentação técnica.

\- prompts/: versões dos prompts.

\- dados/: casos de teste fictícios.

\- resultados/: registros e análises experimentais.

\- src/: pasta reservada para scripts auxiliares.



\## Resultados preliminares



| Teste | Situação | Pontuação |

|---|---|---|

| T01 | Mensagem simples | 4/4 |

| T02 | Múltiplos assuntos | 4/4 |

| T03 | Alto impacto | 4/4 |



Pontuação acumulada: 12/12.



Erros críticos observados: 0.



Os resultados são preliminares e não demonstram superioridade sobre métodos convencionais nem segurança para implantação institucional.



\## Ferramentas utilizadas



\- ChatGPT - GPT-6.2, modo Instantânea.

\- Git.

\- Prompt de Comando do Windows.

\- Bloco de Notas.



Ferramentas previstas para as próximas etapas:



\- GitHub.

\- Python, quando necessário.



\## Reprodução dos experimentos



1\. Consultar o arquivo prompts/prompt\_v1.txt.

2\. Selecionar uma mensagem do arquivo dados/casos\_teste\_basico.csv.

3\. Substituir o campo de mensagem no prompt.

4\. Executar em uma nova conversa temporária do ChatGPT.

5\. Registrar a resposta original.

6\. Avaliar conforme os critérios do memorando técnico.



A reprodução está sujeita à disponibilidade do modelo,

à variação das respostas e às configurações da plataforma.



\## Documentação e evidências



\- \[Memorando técnico](MEMORANDO\_TECNICO.md)

\- \[Análise de funcionalidades](docs/analise\_funcionalidades.md)

\- \[Prompt V1](prompts/prompt\_v1.txt)

\- \[Casos de teste](dados/casos\_teste\_basico.csv)

\- \[Resultados consolidados](resultados/resultados\_basico.csv)



\## Etapas do projeto



\- \[x] Nível Básico

\- \[ ] Nível Intermediário

\- \[ ] Nível Avançado



\## Vídeo de apresentação



A desenvolver após a conclusão dos três níveis.



\## Status



Nível Básico concluído.



Próxima etapa: Nível Intermediário.



