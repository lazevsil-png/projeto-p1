# Governança e controles operacionais

**P1 – Nível Avançado | Larissa Silva de Azevedo**

## 1. Modelo de governança proposto

A instituição deve manter a responsabilidade sobre o atendimento, mesmo que um fornecedor processe textos. O desenho proposto é de apoio à classificação, não de substituição do atendimento humano. Os controles são requisitos para reconsiderar uma implantação, não funcionalidades implementadas neste P1.

| Papel institucional hipotético | Responsabilidade |
|---|---|
| Direção / controlador | Aprovar finalidade, escopo, recursos, riscos aceitos e interrupção/expansão; garantir responsabilidade institucional |
| Coordenação de atendimento | Definir categorias, regras de encaminhamento e padrões de qualidade; designar revisores e tratar divergências |
| Equipe de TI e segurança | Implementar restrição de acesso, validação de dados e saídas, logs, contingência e testes de segurança |
| Área de privacidade / encarregado, quando aplicável | Orientar análise de dados e direitos, avaliar riscos e apoiar incidentes, contratos e eventual RIPD |
| Revisores autorizados | Conferir sugestões, corrigir categorias e selecionar destino; registrar divergência e encaminhar casos críticos |
| Autoridades acadêmica e financeira | Analisar solicitações de alto impacto e tomar decisões conforme regulamentos; não delegar decisão ao modelo |
| Fornecedor de IA | Cumprir obrigações pactuadas segundo papel efetivo na operação; informar limitações e incidentes conforme condições aplicáveis |

A instituição tenderia a ser controladora dos dados utilizados para o atendimento. O papel do fornecedor não é presumido: dependerá do fluxo, das finalidades que determina e das instruções efetivamente aplicáveis. A ANPD distingue controlador e operador conforme suas funções no tratamento. Consulte [riscos e LGPD](riscos_lgpd.md). A estrutura organizacional não foi fornecida; os papéis são propostas.

## 2. Fluxo conceitual

1. Receber a solicitação em ambiente institucional.
2. Verificar escopo e necessidade de dados. Bloquear identificadores desnecessários, anexos e informações sensíveis antes de qualquer processamento externo.
3. Usar formulário, regras e fonte oficial para demandas estruturadas. Quando texto livre exigir interpretação, testar a V3 apenas como sugestão de classificação.
4. Validar a saída por lista de categorias permitidas (CAT01–CAT08) e formato esperado; não interpretar texto do estudante ou do modelo como comando de sistema. Em eventual implementação, converter a indicação de revisão em campo validado ou exigir revisão, não confiar exclusivamente em texto livre. Essa mudança deve ser testada antes do uso.
5. Na fase simulada, revisor humano confere todas as sugestões e registra concordância ou correção. Em cenário futuro, casos de risco, ambiguidade, manipulação, falha de validação e conflitos continuam sujeitos a revisão.
6. Encaminhar somente após validação de categoria e consulta à tabela categoria–setor aprovada pela instituição. Não inferir destinos inexistentes; seguir fallback humano se a tabela não resolver.
7. Decisões acadêmicas e financeiras permanecem no procedimento formal e não podem ser executadas pelo LLM.

```mermaid
flowchart TD
    A[Mensagem] --> B[Validar escopo e dados]
    B -->|Dados inadequados ou risco identificado| H[Revisão humana]
    B -->|Demanda estruturada| R[Regras e fontes oficiais]
    B -->|Texto livre elegível| L[LLM V3: sugestão]
    L --> V[Validação externa da saída]
    V --> H
    R --> C[Validação da classificação]
    H --> C
    C --> E[Tabela aprovada categoria-setor]
    E -->|Conflito ou alto impacto| D[Responsável humano competente]
    E -->|Demais casos| S[Destino institucional]
```

Diagrama conceitual de uma eventual operação supervisionada, não do protótipo executado. Na simulação não há envio, roteamento real, consulta a registros ou decisão.

## 3. Controles de autorização e fallback

| Evento detectado | Conduta |
|---|---|
| Formato inválido ou categoria fora da lista | Não executar nenhuma ação; registrar falha e revisar |
| CAT08 por informação insuficiente | Solicitar esclarecimento pelo processo humano; não presumir informação |
| CAT08 fora do escopo | Encaminhar para regra de escopo, conforme política aprovada; não responder com fatos inventados |
| Alta relevância acadêmica/financeira, tentativa de manipulação ou conflito entre assuntos | Revisão por pessoa autorizada, sem ação automática |
| Dado pessoal não necessário ou sensível, arquivo anexado | Não enviar ao modelo; acionar fluxo humano apropriado |
| Falha de serviço ou alteração não aprovada | Desabilitar uso do LLM; manter atendimento por regras ou humanos |

A LLM será desprovido de permissões para confirmar transações, alterar nota, conceder descontos, consultar dados acadêmicos ou enviar mensagens em nome da instituição. A proibição deve ser técnica e administrativa, não apenas uma instrução no prompt.

## 4. Rastreabilidade e controle de mudanças

Registrar, no ambiente autorizado: identificador do caso, data, versão do prompt, identificação do modelo/configuração quando disponível, categorias sugeridas, categorias confirmadas, indicação de revisão e decisão do revisor. Não armazenar texto pessoal em repositório público. Em ambiente real, conteúdo de logs deve ser minimizado, protegido e vinculado à política de retenção.

Cada mudança de modelo, prompt, regras ou autorização deverá ter justificativa registrada, teste de regressão independente e aprovação antes de adoção. Manter versão anterior e procedimento de retorno ao atendimento convencional. Monitorar falsos positivos, falsos negativos, encaminhamentos omitidos/desnecessários, erros críticos e diferenças entre estratos. O procedimento de incidente e contestação é descrito em [riscos e LGPD](riscos_lgpd.md).

## 5. Critérios mínimos para aprovação

- Dados, finalidade, responsabilidades e regras institucionais documentados.
- Saída validada de forma independente e permissões restritas.
- Capacidade de revisão humana e contingência demonstrada.
- Testes de qualidade, viés, segurança, repetibilidade e desempenho em conjunto independente realizados.
- Avaliação de privacidade, termos do fornecedor, retenção e eventual transferência internacional antes de dados reais.
- Registro de critérios de interrupção e responsável autorizado a desabilitar o fluxo.

A V3 forneceu indicação textual de revisão nos cinco casos previstos do conjunto original. Isso não comprova funcionamento de nenhum controle externo descrito nesta proposta. A governança deverá ser implementada e testada separadamente.
