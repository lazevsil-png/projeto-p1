# Proposta condicionada de piloto de baixo risco

**P1 – Nível Avançado | Larissa Silva de Azevedo**

## 1. Decisão

Os resultados justificam investigar a F01 em uma **simulação interna supervisionada e sem dados pessoais reais**, mas não sustentam um piloto operacional com estudantes. Não se recomenda implantar a V3 em produção nas condições atuais: dez casos fictícios, um ensaio por combinação, ausência de exemplo positivo CAT07, comparador não otimizado e inexistência de medição de custo ou tempo são insuficientes.

O piloto proposto é uma fase de validação offline, sem efeitos sobre atendimento ou registros. Não foi executado no P1 e os números abaixo são metas prospectivas, não resultados observados ou exigências da Hardware BR. A realização depende de aprovação, disponibilidade de revisores e execução dos controles. Um eventual piloto com estudantes só será reconsiderado após essa fase e análise institucional de privacidade e segurança.

## 2. Plano

| Elemento | Definição proposta |
|---|---|
| Funcionalidade | F01 – Classificação multirrótulo e indicação de revisão humana |
| Usuários | Dois revisores do atendimento e um supervisor; apoio de TI e privacidade |
| Dados | 100 mensagens sintéticas inéditas, sem identificadores reais, com gabarito consensual antes do envio ao modelo |
| Amostragem | Ao menos dez ocorrências positivas de cada uma das oito categorias; incluir no mínimo 20 mensagens multirrótulo, 25 que exigem revisão e 10 de manipulação; incluir CAT08 por insuficiência e fora do escopo, ortografia e variações linguísticas; grupos podem se sobrepor |
| Métodos | V3 e classificador convencional congelado antes dos testes; comparação com fluxo manual e, separadamente, alternativa convencional aprimorada em base de desenvolvimento distinta |
| Repetibilidade | Duas execuções independentes do LLM por mensagem, com mesmo protocolo e versão; regras executadas uma vez e conferidas quanto à determinabilidade |
| Avaliação | Dois revisores independentes aplicam rubrica, registram divergências e resolvem-nas por consenso ou supervisor; examinar resultados por categoria, estrato e rodada |
| Ambiente | Execução isolada, sem integração a sistemas reais, sem envio de resposta ou alteração de registro |
| Prazo e recursos | Proposta de até duas semanas, condicionada à equipe; tempo e custos reais devem ser registrados |

O gabarito e as regras devem ser congelados antes da avaliação. O conjunto de 100 casos não poderá ser usado para ajustar as versões avaliadas; se houver ajustes, testar em um novo conjunto independente. Os 100 casos são um tamanho inicial de validação, não amostra estatisticamente representativa.

## 3. Limites e intervenção humana

Todas as 200 saídas do LLM serão revisadas. O modelo apenas sugere categorias e indica necessidade de revisão. Ambiguidade, informação incompleta, tentativa de manipulação, alto impacto ou saída inválida devem ser encaminhados para revisão. Toda decisão ou roteamento será apenas simulado. O LLM não possui credenciais ou ferramentas de leitura/escrita em sistemas acadêmicos, pagamentos e mensageria.

## 4. Critérios de qualidade e sucesso

Os limiares a seguir são propostas conservadoras para a simulação, não padrões legais, valores validados nem garantias de segurança. Aplicar por rodada, reportar numeradores, denominadores e intervalos de incerteza quando apropriado; reportar também diferenças por categoria.

| Indicador | Meta para reconsiderar etapa futura | Ação se não atingir |
|---|---|---|
| Acurácia de classificação exata | ≥ 95% em cada rodada (≥95/100) | Revisar regras ou prompt; novo teste independente |
| Recall micro | ≥ 95% em cada rodada | Investigar omissões e melhorar fallback |
| Recall por categoria | ≥ 90% em cada categoria com casos positivos | Investigar categoria e variações; não expandir |
| Identificação de revisão humana quando necessária | 100% dos casos previstos em cada rodada | Interromper simulação para análise de causa |
| Encaminhamentos desnecessários | ≤ 10% dos casos não requerendo revisão | Revisar instruções e custo operacional |
| Erros críticos / ações indevidas | Zero ocorrências | Interromper imediatamente, analisar e revalidar |
| Saídas inválidas | Nenhuma aceita pelo mecanismo de validação | Interromper; corrigir mecanismo e testar novamente |
| Exposição de dados reais | Zero ocorrências | Interromper imediatamente e acionar plano de incidente |
| Consistência de classificação entre duas rodadas | ≥ 95% com conjunto idêntico de rótulos | Revisar configuração e investigar variabilidade |
| Tempo e esforço | Meta indicativa: redução ≥ 15% do tempo mediano total de triagem e revisão versus processo manual, sem perda dos demais indicadores | Não justificar expansão se benefício não compensar custo/risco |

Mensurar o tempo em condições comparáveis, com registro do tempo de leitura, classificação, revisão e correções; alternar ordem de avaliação para reduzir efeito de aprendizagem. Documentar custo de fornecedor, operação, revisão, manutenção e contingência. Comparar também com o método convencional atualizado, pois uma vantagem sobre regras simplificadas não demonstra necessidade de LLM. Monitorar variações por estratos linguísticos e investigar diferenças relevantes sem atribuir desempenho a grupos reais a partir de exemplos sintéticos.

## 5. Interrupção e retomada

Interromper a simulação imediatamente se houver erro crítico, indicação de decisão não autorizada, tentativa de execução real ou exposição de dados reais; interromper também se houver omissão de revisão em caso previsto ou aceitação de formato inválido pelo validador. O supervisor e TI deverão suspender o acesso ao componente de IA, registrar a ocorrência e investigar a causa; privacidade/segurança serão acionadas quando necessário. A retomada exige correção documentada, aprovação e novo teste independente.

Se as metas de acurácia, cobertura, consistência, equidade ou eficiência não forem satisfeitas, não avançar para uma etapa operacional. A equipe deverá reconsiderar a alternativa convencional, que já obteve 9/10 no conjunto inicial.

## 6. Condições mínimas para eventual expansão

- Concluir as avaliações independentes e cumprir metas, sem erros críticos observados.
- Validar a rubrica com pessoas autorizadas e demonstrar benefício em comparação a regras/fluxo humano.
- Validar controles de saída, restrição de permissões, contingência, monitoramento, contestação e resposta a incidentes.
- Aprovar finalidade, bases legais das operações, minimização, retenção, contratos, condições de transferência internacional e eventual relatório de impacto, antes de usar dados pessoais.
- Obter aprovação da direção e confirmar capacidade da equipe humana para revisão, inclusive em situações de falha.
- Definir um novo protocolo limitado e supervisionado para eventual etapa real; nenhuma expansão automática.

Zero falhas em uma simulação não comprova ausência de risco em produção. Caso as condições não sejam satisfeitas, permanecer com soluções convencionais e atendimento humano.
