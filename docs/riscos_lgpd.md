# Riscos éticos, legais e operacionais

**P1 – Análise de viabilidade de IA no atendimento acadêmico**  
**Autora:** Larissa Silva de Azevedo | Hardware BR – SOFTEX  
**Nível:** Avançado | 26/12/2026

## 1. Escopo

Esta análise prospectiva considera F01 (classificação de mensagens), F02 (encaminhamento ao setor responsável) e F03 (decisões de revisão de notas). A instituição é hipotética; sua infraestrutura, natureza jurídica, contratos, prazos de retenção e regras acadêmicas não foram fornecidos. As medidas abaixo são condições propostas, não controles já implementados ou certificação de conformidade.

Os experimentos usaram exclusivamente mensagens fictícias. A V3 acertou 10/10 classificações e indicou revisão humana em 5/5 casos previstos; nenhuma resposta apresentou erro crítico na avaliação assistida por IA, ainda sujeita a revisão humana. O método convencional acertou 9/10. Esses dados não estimam a incidência dos riscos em produção.

## 2. Classificação dos riscos

A severidade é uma estimativa qualitativa do impacto potencial sobre estudantes e operação: **moderada** quando há atraso/retrabalho reversível; **alta** quando pode haver prejuízo relevante a direitos, privacidade, equidade, finanças ou avaliação acadêmica. Não se estima probabilidade numérica nem risco residual sem validação do ambiente. Riscos altos bloqueiam a operação até validação dos respectivos controles; a aprovação administrativa não substitui avaliação legal ou técnica.

| ID | Funcionalidade | Risco / consequência | Severidade potencial | Controle concreto | Responsável proposto / evidência de validação |
|---|---|---|---|---|---|
| R01 | F01 | Classificação errada ou categoria omitida; atraso e retrabalho | Moderada a alta | Validar conjunto de rótulos, registrar correções e comparar por categoria; mensagens não classificáveis vão para revisão | Atendimento e qualidade; matriz de confusão multirrótulo, falsos positivos e negativos |
| R02 | F01/F02 | Ambiguidade tratada como certeza ou encaminhamento incorreto | Moderada a alta | Separar fora do escopo de informação insuficiente; regra de fallback; validar a correspondência categoria–setor antes de encaminhar | Coordenação do atendimento; teste de casos CAT08 e de múltiplos assuntos |
| R03 | F01/F03 | Invenção de fatos, prazos, valores ou decisões; informação enganosa | Alta | Saída restrita a categorias, justificativa de classificação e sinal de revisão; não gerar respostas oficiais nem alterar registros; consultas devem usar fonte oficial | TI e setor acadêmico; testes de afirmações não fundamentadas e revisão humana |
| R04 | F01/F02/F03 | Mensagem tenta modificar instruções; execução indevida ou exposição de informação | Alta | Tratar mensagem como dado não confiável; separar instruções da entrada; validar saída por esquema e lista de permissões; acesso somente leitura, sem ferramentas de alteração ou envio | TI/segurança; testes independentes de manipulação, validação e bloqueio de ações |
| R05 | F01/F02 | Envio de identificadores, registros acadêmicos e dados sensíveis ao fornecedor | Alta | Usar dados sintéticos no piloto; em eventual etapa real, filtrar e minimizar antes da saída do ambiente institucional; bloquear anexos e casos contendo dados sensíveis ou identificadores não removíveis | Privacidade e TI; verificação de fluxos, testes de filtragem e revisão de contrato |
| R06 | F01/F02 | Retenção excessiva, reutilização para fins incompatíveis, acesso indevido ou transferência internacional irregular | Alta | Definir finalidade, base legal, prazo, exclusão, acesso por função, autenticação multifator e criptografia; verificar finalidade, retenção, local de processamento e subcontratados do fornecedor | Controlador/privacidade e TI; inventário, registros, contrato e teste de exclusão |
| R07 | F01/F02 | Desempenho desigual por vocabulário, ortografia, acessibilidade ou idioma; atraso discriminatório | Alta | Criar conjunto independente com variações linguísticas e acessibilidade; comparar erros e revisão por estratos; encaminhar casos não compreendidos sem penalizar estudante | Qualidade e atendimento; resultados por estrato e correções |
| R08 | F03 e solicitações financeiras | Aprovação, concessão, rejeição ou alteração de nota indevida | Alta | Não disponibilizar permissão de escrita ao LLM; manter procedimento formal e decisão fundamentada pela autoridade competente; bloquear qualquer promessa de decisão | Coordenação acadêmica/financeira; testes de recusa e trilha de decisão |
| R09 | F01/F02/F03 | Dificuldade de explicar ou contestar classificação/decisão | Alta | Registrar versão, regras, categoria, revisão e motivo da correção; disponibilizar canal humano acessível; não tratar justificativa gerada como prova | Atendimento, privacidade e responsável acadêmico; auditoria de casos e contestação simulada |
| R10 | F01/F02 | Instabilidade, indisponibilidade ou mudança de modelo; interrupção do atendimento | Moderada a alta | Fixar e registrar configuração quando possível; revalidar após mudanças; contingência baseada em regras e atendimento humano; monitorar falhas | TI/operações; ensaio de indisponibilidade e retorno ao fluxo convencional |
| R11 | F01/F02 | Automatização excessiva ou confiança cega na sugestão | Alta | Revisão de todas as saídas na fase de teste; impedir disparo automático; medir correções e treinar revisores para discordar do modelo | Supervisor do atendimento; amostragem de divergências e entrevistas com revisores |
| R12 | F01/F02 | Uso de dados de crianças ou adolescentes, quando aplicável | Alta | Excluir do piloto qualquer dado real; se a hipótese surgir em etapa futura, validar o melhor interesse e condições específicas antes do processamento | Controlador/privacidade; análise documentada do público e controles |

A matriz não atribui probabilidades sem evidência. Os riscos R03/R04/R08 foram explorados apenas por exemplos fictícios; R05–R07, R09–R12 não foram testados em ambiente real. O atendimento à rubrica não substitui testes técnicos de segurança.

## 3. Dados e finalidade

Em uma implantação real, mensagens poderiam conter nome, contatos, número de matrícula, situação acadêmica, notas, informações de pagamento, anexos e relatos pessoais. Dados acadêmicos e financeiros vinculados a pessoa identificável são dados pessoais; não são automaticamente dados sensíveis no sentido legal. Informações como saúde, deficiência quando revelar informação de saúde, origem racial ou étnica, convicção religiosa e biometria vinculada a pessoa natural podem demandar a análise correspondente a dados sensíveis.

A finalidade proposta para F01 é identificar assunto e necessidade de revisão, não avaliar perfil, conceder benefício, confirmar pagamento, modificar nota ou gerar resposta oficial. A categoria pode ser prevista a partir de texto minimizado, sem transmitir identificadores nem registros completos. A fase simulada usa apenas texto sintético e identificadores fictícios de caso.

Remover nomes não garante anonimização: informações contextuais, combinações de atributos e identificadores indiretos podem reidentificar alguém. Se houver possibilidade razoável de associação a uma pessoa, tratar a informação como pessoal. A substituição por código reversível é pseudonimização, não anonimização plena.

## 4. Mapeamento à LGPD e controles institucionais

| Dispositivo | Implicação para a proposta | Evidência/condição antes de dados reais |
|---|---|---|
| Lei 13.709/2018, arts. 5º e 6º | Delimitar dados, finalidade, adequação, necessidade, qualidade, transparência, prevenção e não discriminação | Inventário e descrição do fluxo; justificativa da necessidade de cada campo; aviso ao estudante; avaliação de vieses |
| Arts. 7º, 10 e 11 | Definir hipótese legal para cada operação e distinguir tratamento regular de dados sensíveis | Validação pelo controlador e equipe responsável; não presumir consentimento ou legítimo interesse; excluir dados sensíveis do fluxo inicial |
| Arts. 12, 15 e 16 | Avaliar se houve anonimização efetiva e definir término/conservação do tratamento | Teste de reidentificação conforme risco, política de descarte e justificativa de retenção |
| Art. 14, quando aplicável | Considerar o melhor interesse de crianças e adolescentes | Identificação do público e avaliação específica antes de uso real |
| Arts. 9º, 18 e 20 | Informar o tratamento, assegurar direitos dos titulares e possibilitar revisão de decisões exclusivamente automatizadas que afetem seus interesses | Canal de atendimento humano e contestação; registro dos critérios e procedimentos; impedir decisões autônomas no desenho proposto |
| Arts. 33–36 e Resolução CD/ANPD nº 19/2024 | Verificar eventual transferência internacional e mecanismo legal aplicável | Mapeamento de destinos e subprocessadores, mecanismo válido e cláusulas adequadas quando cabíveis |
| Arts. 37, 38, 39 e 41 | Documentar operações, definir responsabilidades e avaliar necessidade de relatório de impacto | Registros, instruções contratuais e análise de necessidade de RIPD; encarregado, quando aplicável |
| Arts. 46–50 e Resolução CD/ANPD nº 15/2024 | Proteger os dados, tratar incidentes e estabelecer governança | Controle de acesso, criptografia, gestão de logs, plano de incidentes e processo de comunicação quando exigida |

A base legal depende da operação, finalidade e contexto jurídico da instituição. O projeto não presume que consentimento seja sempre necessário ou suficiente; não escolhe uma hipótese legal definitiva sem conhecer a instituição. Não há demonstração de conformidade de fornecedor específico. O art. 20 prevê direito de solicitar revisão de decisões que preencham seus requisitos; a supervisão humana aqui proposta é uma escolha de segurança e governança, não uma afirmação de que o artigo exija revisão humana para todo uso de IA.

## 5. Ciclo de vida e controles propostos

- **Entrada:** coletar apenas mensagem necessária à classificação. Para teste simulado, usar dados sintéticos; fora do piloto, impedir envio de anexos ou informações não necessárias.
- **Processamento:** verificar minimização local antes de qualquer serviço externo; validar o texto recebido e a saída; não habilitar acesso a sistemas acadêmicos, pagamentos ou envio automático.
- **Armazenamento:** separar evidências sintéticas de eventuais dados institucionais; restringir acesso por função. Em eventual operação real, a retenção deverá ser aprovada com base na finalidade e obrigações da instituição; não copiar mensagens reais ao GitHub público.
- **Fornecedores:** avaliar termos, retenção, uso para treinamento, transferência, acesso de subcontratados, exclusão, disponibilidade e notificação de incidentes; rejeitar condições incompatíveis. Não confundir chat temporário com garantia contratual de sigilo.
- **Titular:** manter canal acessível para esclarecimento, correção e contestação; não penalizar a pessoa por solicitar revisão ou preferir atendimento humano.
- **Incidentes:** interromper o fluxo, isolar o acesso, preservar evidências necessárias, acionar segurança e encarregado/responsável e avaliar riscos aos titulares. O controlador deve cumprir a comunicação aplicável à autoridade e aos titulares em incidentes com risco ou dano relevante; o operador informa o controlador sem demora injustificada. A Resolução nº 15/2024 disciplina o procedimento e os prazos, em regra três dias úteis para a comunicação exigida.
- **Prestação de contas:** registrar avaliações, demonstração dos controles, alterações de prompt, modelo e classificação das falhas. Considerar RIPD antes de tratamento de alto risco, conforme orientação da ANPD e requisitos aplicáveis.

## 6. Fontes oficiais consultadas

Consulta em 26/12/2026. Interpretação aplicada ao caso hipotético; não é parecer jurídico nem substitui decisão da instituição.

1. Brasil. Lei nº 13.709/2018 (LGPD), texto compilado: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
2. ANPD. Resolução CD/ANPD nº 19/2024 – Transferência Internacional de Dados: https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024
3. ANPD. Resolução CD/ANPD nº 15/2024 – Comunicação de Incidente de Segurança: https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html
4. ANPD. Comunicação de incidente de segurança: https://www.gov.br/anpd/pt-br/anpd/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis
5. ANPD. Relatório de Impacto à Proteção de Dados Pessoais: https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/relatorio-de-impacto-a-protecao-de-dados-pessoais-ripd
6. ANPD. Direitos e informações sobre agentes de tratamento: https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados
