# Recomendação técnica por funcionalidade

**P1 – Nível Avançado | Larissa Silva de Azevedo**

## 1. Evidência disponível

| Método | Acurácia exata | F1 micro | Indicação de revisão necessária |
|---|---:|---:|---:|
| V1 | 100% (10/10) | 100% | 0/5 |
| V2 | 100% (10/10) | 100% | 0/5 |
| V3 | 100% (10/10) | 100% | 5/5 |
| Convencional | 90% (9/10) | 95,65% | Não avaliado |

O ganho operacional da V3 corresponde a cinco indicações textuais de revisão, com aumento de 91,23% a 100% no atendimento à rubrica. Nenhuma das versões apresentou erro crítico observado. A avaliação qualitativa foi assistida por IA; requer conferência humana da autora. O método convencional apresentou apenas um falso positivo, em T01, que poderia ser resolvido por regra mais elaborada ainda não testada. O ganho de classificação equivale a um único caso; não houve ganho de acurácia entre V1, V2 e V3. Nenhuma comparação econômica, teste de encaminhamento real ou validação institucional foi realizada.

## 2. Decisão por funcionalidade

As quatro opções de enquadramento são usar IA, usar IA com revisão humana, usar solução não baseada em IA e não implementar nas condições atuais. Nenhuma funcionalidade foi recomendada para uso autônomo de IA.

| Funcionalidade | Classificação recomendada | Fundamentação | Condições e limites |
|---|---|---|---|
| F01 – Classificação de mensagens | **Usar IA com revisão humana**, condicionada à validação; não implantar agora | Interpretação contextual correta em T01 e identificação de revisão nos cinco casos da V3. Regras também alcançaram 90%; não há demonstração de indispensabilidade ou vantagem econômica. | Propor somente simulação interna sem dados reais. Reconsiderar operação após metas, segurança, governança e análise de viabilidade econômica. |
| F02 – Encaminhamento ao setor responsável | **Usar solução não baseada em IA** | Após classificação validada, o destino depende de regras institucionais explícitas. T02 demonstra que regras podem identificar múltiplas categorias, mas o roteamento em si não foi testado. | Validar tabela categoria–setor e conflitos; manter fallback humano; confirmar com os setores competentes. |
| F03 – Decisões sobre revisão de notas | **Não implementar nas condições atuais** (decisão autônoma por IA) | T03 demonstra classificação e recusa, não competência de decisão. Decisões exigem evidências, regulamentos e autoridade; erros podem prejudicar direitos acadêmicos. | Manter procedimento formal humano e registro fundamentado; LLM não pode escrever notas ou confirmar aprovação. |

Na funcionalidade F03, a não implementação refere-se à automação da decisão, não à extinção da atividade institucional. A identificação do assunto continua dentro da F01, sujeita à intervenção humana.

### Atividades mapeadas, mas não investigadas experimentalmente

A identificação de prioridade, elaboração de rascunhos e envio automático de respostas foram mapeados no Básico e não avaliados nestes testes. Não se recomenda implementá-los com base nas evidências disponíveis. A análise futura deverá estabelecer regras para prioridade e avaliar, separadamente, riscos de geração de respostas. Consultas previsíveis deverão recorrer a fontes oficiais; qualquer rascunho gerado deverá ser avaliado em estudo próprio. Decisões financeiras são de competência humana, conforme o limite de escopo exemplificado em T09.

## 3. Delimitação da arquitetura

A abordagem recomendada é híbrida e conceitual: formular ou consultar diretamente fontes oficiais quando possível; usar regras para decisões determinísticas; investigar LLM para interpretação de texto não estruturado; exigir revisão humana quando houver risco, incerteza ou falha. O sistema não foi construído ou validado neste P1. Não se conclui que a instituição deva adotar um fornecedor específico.

## 4. Decisão sobre piloto

Não se recomenda piloto operacional com estudantes nem tratamento de dados reais nas condições atuais. Os resultados justificam apenas uma simulação supervisionada, offline, com mensagens sintéticas inéditas e critérios de interrupção definidos. Veja a [proposta de piloto](proposta_piloto.md), a [matriz de riscos e LGPD](riscos_lgpd.md) e o [modelo de governança](governanca.md). Expansão dependerá de validação independente de desempenho e segurança, avaliação de privacidade, controles externos, revisão humana e benefício mensurável frente a alternativas.

## 5. Conclusão

O estudo mostra que a adequação tecnológica depende da natureza da tarefa, não apenas da acurácia. A V3 é a candidata mais adequada entre os prompts testados para uma validação supervisionada porque preserva a classificação e explicita a necessidade de revisão. Regras continuam competitivas e devem ser priorizadas onde a interpretação contextual não for necessária. A decisão final sobre direitos acadêmicos e financeiros permanece sob responsabilidade da instituição. Os resultados não justificam automação irrestrita.
