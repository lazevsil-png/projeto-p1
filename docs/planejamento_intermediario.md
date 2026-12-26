# Planejamento experimental - Nível Intermediário

## 1. Objetivo

Avaliar a influência de modificações controladas no prompt

sobre a qualidade da classificação de mensagens acadêmicas,

comparando os resultados com uma alternativa convencional.

## 2. Perguntas de investigação

- A explicitação de critérios de incerteza melhora a classificação de mensagens ambíguas?

- A inclusão de instruções de encaminhamento humano melhora o tratamento de situações de risco?

- Em quais situações regras determinísticas são suficientes?

- Quais limitações permanecem após as modificações dos prompts?

## 3. Métodos avaliados

- V1: prompt original do nível Básico.

- V2: inclusão de critérios de tratamento de ambiguidades e informações incompletas.

- V3: inclusão de critérios de encaminhamento humano sobre a versão V2.

- Método convencional: classificação por regras determinísticas em Python.

## 4. Condições experimentais

- Ferramenta: ChatGPT.

- Modelo previsto: GPT-6.2.

- Modo: Instantânea.

- Ambiente: nova conversa temporária para cada execução.

- Casos de teste: 10 mensagens fictícias.

- Execuções: uma por caso e versão.

- Total previsto: 30 respostas do LLM e 10 resultados convencionais.

## 5. Controle experimental

As mesmas mensagens serão utilizadas em todos os métodos.

Os resultados esperados e os critérios de avaliação serão

definidos antes da execução dos testes.

As versões dos prompts serão preservadas em arquivos separados.

As respostas originais serão registradas sem correções posteriores.

Eventuais mudanças no protocolo serão documentadas e justificadas.

## 6. Limitações

- Conjunto experimental reduzido.

- Mensagens fictícias.

- Ausência de validação institucional.

- Uma execução por condição experimental.

- Parâmetros internos de geração não controlados.

- Possibilidade de influência de contexto da plataforma.

- Ausência de avaliação independente por múltiplos avaliadores.

Os resultados terão caráter exploratório e não permitirão

generalizações sobre o desempenho em produção.

## 7. Resultados

A rodada experimental foi realizada com 30 respostas do LLM e dez classificações convencionais. Os resultados e as limitações estão registrados na [análise comparativa](analise_comparativa.md). A avaliação qualitativa foi realizada com apoio de IA e requer revisão humana.
