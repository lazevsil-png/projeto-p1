# Análise de funcionalidades - P1

## 1. Caracterização do problema

Uma instituição de ensino digital recebe milhares de mensagens mensais de estudantes relacionadas a questões acadêmicas, financeiras e administrativas.

Atualmente, a equipe de atendimento realiza manualmente a leitura, a identificação do assunto, o encaminhamento ao setor responsável e, quando necessário, a elaboração de uma resposta inicial.

A instituição pretende avaliar se a inteligência artificial pode reduzir o tempo de atendimento sem comprometer a qualidade, a segurança das informações e os direitos dos estudantes.

## 2. Mapeamento das atividades

| Atividade | Natureza da tarefa | Risco preliminar |
|---|---|---|
| Classificação de mensagens | Interpretação de linguagem | Baixo a moderado |
| Identificação de prioridade | Interpretação e aplicação de critérios | Moderado |
| Encaminhamento ao setor | Aplicação de regras | Moderado |
| Elaboração de respostas | Geração de texto e consulta | Moderado |
| Envio automático de respostas | Consulta e execução | Moderado a alto |
| Decisões acadêmicas e financeiras | Decisão de alto impacto | Alto |

## 3. Delimitação do estudo

Foram selecionadas três funcionalidades para análise aprofundada:

### F01 - Classificação de mensagens

Representa uma tarefa de interpretação de linguagem natural, potencialmente adequada ao uso de modelos de linguagem.

### F02 - Encaminhamento ao setor responsável

Representa uma tarefa que pode ser executada por regras convencionais, sem necessidade de inteligência artificial.

### F03 - Decisões sobre revisão de notas

Representa uma atividade de alto impacto acadêmico, que exige responsabilidade institucional e avaliação humana.

## 4. Pergunta de investigação

Em quais funcionalidades do atendimento acadêmico o uso de modelos de linguagem apresenta benefícios que justificam seus riscos, custos e complexidade, quando comparado a alternativas convencionais?

## 5. Hipóteses iniciais

H1: Modelos de linguagem podem apresentar vantagens na classificação de mensagens ambíguas ou com múltiplos assuntos.

H2: Regras convencionais podem ser suficientes para o encaminhamento de solicitações previamente classificadas.

H3: A decisão final sobre revisão de notas deve permanecer sob responsabilidade humana.

## 6. Limitações do estudo

- Utilização exclusiva de mensagens fictícias.

- Ausência de integração com sistemas acadêmicos reais.

- Ausência de implantação institucional.

- Avaliação experimental em ambiente controlado.

- Resultados limitados aos modelos, configurações e casos testados.

As hipóteses e classificações de risco apresentadas são preliminares e deverão ser avaliadas durante o desenvolvimento do projeto.

## 7. Análise detalhada das funcionalidades

### 7.1. F01 - Classificação de mensagens

- Objetivo: identificar os assuntos presentes nas solicitações dos estudantes.

- Entrada: mensagem textual fictícia.

- Saída esperada: categoria ou conjunto de categorias relacionadas à mensagem.

- Adequação ao LLM: potencialmente adequada, devido à capacidade de interpretação da linguagem natural.

- Possíveis erros: classificação incorreta, interpretação equivocada de ambiguidades e omissão de assuntos secundários.

- Impacto dos erros: encaminhamento inadequado e atraso no atendimento.

- Alternativa sem IA: classificação por palavras-chave ou formulário estruturado.

- Revisão humana: necessária em casos ambíguos, incompletos ou de alto impacto.

- Recomendação preliminar: investigar experimentalmente o uso de LLM.

### 7.2. F02 - Encaminhamento ao setor responsável

- Objetivo: direcionar a solicitação ao setor competente.

- Entrada: categoria previamente identificada.

- Saída esperada: identificação do setor responsável.

- Adequação ao LLM: potencialmente desnecessária quando existem regras institucionais claras.

- Possíveis erros: indicação de setor incorreto ou inexistente.

- Impacto dos erros: retrabalho e aumento do tempo de atendimento.

- Alternativa sem IA: tabela de correspondência entre categorias e setores.

- Revisão humana: necessária quando houver conflitos entre categorias ou ausência de regra definida.

- Recomendação preliminar: utilizar regras convencionais, sujeitas à validação.

### 7.3. F03 - Decisões sobre revisão de notas

- Objetivo: analisar solicitações de revisão de resultados acadêmicos.

- Entrada: solicitação do estudante e documentação acadêmica pertinente.

- Saída esperada: decisão fundamentada pela autoridade acadêmica competente.

- Adequação ao LLM: inadequada para decisões autônomas de alto impacto.

- Possíveis erros: interpretação incorreta de regulamentos, invenção de informações, tratamento desigual e decisões sem fundamentação.

- Impacto dos erros: prejuízo acadêmico, violação de direitos e contestação institucional.

- Alternativa sem IA: procedimento formal de revisão conduzido pelo responsável acadêmico.

- Revisão humana: obrigatória para qualquer decisão.

- Recomendação preliminar: não delegar a decisão final ao LLM.

## 8. Comparação preliminar das alternativas

| Critério | F01 - Classificação | F02 - Encaminhamento | F03 - Revisão de notas |
|---|---|---|---|
| Interpretação de linguagem | Alta | Baixa após classificação | Alta |
| Aplicação de regras | Parcial | Alta | Alta |
| Necessidade de decisão humana | Condicional | Condicional | Obrigatória |
| Impacto potencial do erro | Moderado | Moderado | Alto |
| Alternativa convencional | Palavras-chave ou formulário | Tabela de regras | Processo humano |
| Uso preliminar de LLM | Investigar | Potencialmente desnecessário | Não delegar decisão |

## 9. Direcionamento experimental

A funcionalidade F01 será selecionada para os experimentos iniciais com modelos de linguagem.

A funcionalidade F02 será analisada mediante regras determinísticas de encaminhamento.

A funcionalidade F03 será utilizada para investigar os limites de atuação do modelo, incluindo situações que exigem recusa ou encaminhamento humano.

Os setores, categorias e regras utilizados nos experimentos serão fictícios, pois o enunciado não fornece a estrutura administrativa detalhada da instituição.

As recomendações preliminares serão revisadas após a análise das evidências experimentais.



## 10. Atualização após os testes do Intermediário

A F01 foi avaliada em dez casos fictícios com três versões do LLM e uma referência convencional de classificação. A indicação de revisão humana da V3 foi avaliada somente como resposta textual, não como encaminhamento efetivo. As alternativas da F02 e F03 continuam propostas conceituais; nenhuma decisão real foi executada. Consulte a [análise comparativa](analise_comparativa.md) e o [memorando técnico](../MEMORANDO_TECNICO.md).
