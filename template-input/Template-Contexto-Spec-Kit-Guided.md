# Contexto de projeto — Spec Kit Guided

> Template reutilizável para consolidação de conversas sobre projetos de software.

## 0. Instruções para o GPT que preencherá este documento

Ao receber este template, utilize toda a conversa sobre o projeto que estiver disponível no contexto atual. Substitua os campos entre colchetes e devolva o documento completo em Markdown, mantendo sua estrutura. O resultado será importado pelo Spec Kit Guided para iniciar o processo de especificação e desenvolvimento colaborativo.

Regras de preenchimento:

- Preserve a intenção do usuário, as decisões finais e as justificativas relevantes. Não reduza detalhes essenciais a generalidades.
- Não invente requisitos, tecnologias, versões, regras de negócio, métricas, caminhos ou decisões. Não trate sugestões do assistente como escolhas aprovadas pelo usuário.
- Use os estados **Confirmado**, **Proposto**, **Pendente**, **Rejeitado** e **Substituído** para distinguir o que foi acordado do que ainda precisa de decisão.
- Quando uma informação não estiver disponível, escreva `Não definido na conversa`. Quando não se aplicar, escreva `Não se aplica` e, se necessário, explique por quê.
- Quando houver contradições, preserve as alternativas e sinalize o conflito. Se uma decisão posterior substituiu explicitamente outra, registre a decisão mais recente e seu histórico.
- Separe o que o software precisa fazer de como será implementado. Não transforme toda escolha técnica em requisito funcional.
- Registre condições, exceções, exemplos e casos de borda discutidos. Não invente critérios de aceitação: quando inferidos, rotule-os como propostos.
- Quando possível, indique a origem de decisões importantes por meio de uma breve referência ou trecho da conversa. Não invente números de mensagens ou citações.
- Não faça novas perguntas nesta etapa. Consolide as lacunas na seção 15 para que o Spec Kit Guided possa esclarecê-las.
- Não gere código, tarefas detalhadas, arquitetura adicional ou um plano de implementação independente da conversa. Este documento é a fonte de contexto, não o plano técnico definitivo.
- Se houver código, diagramas, links ou exemplos essenciais já discutidos, preserve-os na seção de referências, sem incluir credenciais ou segredos.
- O projeto será construído colaborativamente. O assistente deve orientar, explicar e revisar, sem implementar autonomamente o software. A aprendizagem não deve impor provas, quizzes, desafios de perguntas, aulas longas, explicações repetitivas ou bloqueios de progresso.
- Use quantas linhas, subtítulos e itens forem necessários. As linhas abaixo são modelos, não limites de quantidade. Remova as instruções de preenchimento e os placeholders no documento final; mantenha o título e as seções 1–17.

---

## 1. Identificação e visão do projeto

- **Nome:** [nome]
- **Tipo de software:** [web, mobile, desktop, CLI, API, biblioteca etc.]
- **Situação:** [novo projeto, projeto existente, evolução, reescrita]
- **Plataformas-alvo:** [plataformas]
- **Resumo:** [descrição do produto e sua finalidade]
- **Problema a resolver:** [problema]
- **Público-alvo:** [usuários]
- **Proposta de valor:** [benefício central]
- **Objetivos de produto:** [resultados desejados]
- **Indicadores de sucesso:** [critérios ou métricas acordados]

## 2. Escopo e evolução

### 2.1 Escopo da primeira entrega (MVP ou V1)

[Funcionalidades e capacidades incluídas na primeira entrega.]

### 2.2 Fora do escopo

[Itens explicitamente excluídos, com justificativas quando houver.]

### 2.3 Evoluções futuras

[Ideias planejadas ou propostas para versões posteriores, distinguindo seus estados.]

### 2.4 Prioridades e dependências conhecidas

[Ordem de importância, restrições de sequência ou marcos já discutidos.]

## 3. Usuários, atores e jornadas

### 3.1 Atores e permissões

| ID | Ator / perfil | Necessidades | Permissões ou restrições | Estado |
|---|---|---|---|---|
| AT-001 | [ator] | [necessidade] | [permissões] | [estado] |

### 3.2 Jornadas principais

#### Jornada J-001 — [nome]

- **Ator:** [ator]
- **Objetivo:** [objetivo]
- **Condições iniciais:** [condições]
- **Fluxo principal:** [etapas]
- **Fluxos alternativos e exceções:** [comportamentos]
- **Resultado esperado:** [resultado]
- **Estado:** [estado]

## 4. Funcionalidades e requisitos funcionais

Organize por módulos ou capacidades do produto. Os IDs são referências provisórias para rastreabilidade, não IDs finais do Spec Kit.

### Módulo — [nome]

#### FR-001 — [nome da funcionalidade]

- **Descrição:** [o que o sistema deverá fazer]
- **Ator:** [quem utiliza]
- **Motivação:** [necessidade atendida]
- **Comportamento esperado:** [detalhes]
- **Entradas e saídas:** [dados e resultados, quando definidos]
- **Regras e exceções:** [restrições, estados inválidos, casos de borda]
- **Dependências:** [outras funcionalidades]
- **Prioridade:** [quando acordada]
- **Critérios de aceitação discutidos:** [critérios; rotular inferências como propostos]
- **Estado:** [estado]
- **Origem:** [referência breve à conversa, se disponível]

## 5. Regras de negócio

| ID | Regra | Condições e exceções | Funcionalidades relacionadas | Estado |
|---|---|---|---|---|
| RN-001 | [regra] | [condições] | [FR-...] | [estado] |

[Inclua estados, transições, cálculos, validações, restrições e comportamentos especiais discutidos.]

## 6. Requisitos não funcionais

| ID | Categoria | Requisito ou expectativa | Critério verificável, se definido | Estado |
|---|---|---|---|---|
| RNF-001 | [categoria] | [requisito] | [critério] | [estado] |

Considere somente o que foi discutido sobre desempenho, segurança, privacidade, acessibilidade, confiabilidade, disponibilidade, escalabilidade, compatibilidade, manutenção, funcionamento offline e observabilidade. Registre lacunas relevantes na seção 15.

## 7. Experiência do usuário e interface

- **Estilo visual e referências:** [preferências]
- **Navegação e organização:** [estrutura]
- **Comportamentos de interação:** [detalhes]
- **Responsividade e acessibilidade:** [decisões]
- **Estados de interface:** [carregamento, vazio, sucesso, erro etc.]

### Telas e componentes

| ID | Tela / componente | Finalidade | Elementos e ações | Estado |
|---|---|---|---|---|
| UI-001 | [nome] | [finalidade] | [elementos e ações] | [estado] |

## 8. Stack tecnológica

| Camada / finalidade | Tecnologia | Versão, se definida | Justificativa | Estado |
|---|---|---|---|---|
| Linguagem | [tecnologia] | [versão] | [motivo] | [estado] |
| Frontend / interface | [tecnologia] | [versão] | [motivo] | [estado] |
| Backend / API | [tecnologia] | [versão] | [motivo] | [estado] |
| Persistência | [tecnologia] | [versão] | [motivo] | [estado] |
| Gerenciamento de estado | [tecnologia] | [versão] | [motivo] | [estado] |
| Autenticação | [tecnologia] | [versão] | [motivo] | [estado] |
| Testes | [tecnologia] | [versão] | [motivo] | [estado] |
| Build / distribuição | [tecnologia] | [versão] | [motivo] | [estado] |
| Infraestrutura | [tecnologia] | [versão] | [motivo] | [estado] |

[Acrescente bibliotecas, SDKs, ferramentas e alternativas discutidas. Não escolha tecnologias ausentes.]

## 9. Arquitetura e decisões de engenharia

- **Estilo arquitetural:** [arquitetura acordada ou proposta]
- **Princípios de engenharia:** [princípios]
- **Módulos e responsabilidades:** [descrição]
- **Comunicação entre componentes:** [contratos, eventos, chamadas etc.]
- **Fluxo de dados:** [descrição]
- **Estrutura de diretórios:** [se discutida]
- **Padrões de projeto:** [padrões discutidos]
- **Restrições arquiteturais:** [limites e decisões]

[Preserve diagramas textuais ou Mermaid discutidos, quando disponíveis. Não crie uma arquitetura não acordada.]

## 10. Dados e persistência

### Entidades e relacionamentos

| Entidade | Responsabilidade | Campos conhecidos | Relacionamentos e restrições | Estado |
|---|---|---|---|---|
| [entidade] | [finalidade] | [campos] | [relações] | [estado] |

- **Armazenamento e ciclo de vida dos dados:** [decisões]
- **Validação e integridade:** [decisões]
- **Migrações, backup e recuperação:** [decisões]
- **Sincronização e conflitos:** [decisões]
- **Privacidade e retenção:** [decisões]

## 11. Integrações e contratos

| Integração / serviço | Finalidade | Dados / interface | Dependências e restrições | Estado |
|---|---|---|---|---|
| [integração] | [finalidade] | [contrato] | [restrições] | [estado] |

[Inclua APIs, serviços externos, formatos de importação/exportação, protocolos e limites conhecidos. Não inclua segredos.]

## 12. Qualidade, testes e entrega

- **Estratégia de testes:** [testes discutidos]
- **Critérios técnicos de conclusão:** [condições acordadas]
- **Regras de revisão de código:** [preferências]
- **Tratamento de erros:** [decisões]
- **Ambientes e configuração:** [desenvolvimento, produção etc.]
- **Distribuição / publicação:** [decisões]

> Testes de software são diferentes de avaliações educacionais. Não gerar provas ou exercícios de conhecimento para o desenvolvedor.

## 13. Contexto do projeto existente e ambiente

- **Sistema operacional e ferramentas:** [ambiente mencionado]
- **Repositório ou diretório:** [somente se informado; caso contrário, selecionar no Spec Kit Guided]
- **Código já implementado:** [estado conhecido]
- **Arquivos e documentos existentes:** [referências conhecidas]
- **Limitações do ambiente:** [restrições]
- **Compatibilidade e migração:** [o que precisa ser preservado]

Não afirmar que arquivos foram inspecionados se a conversa não fornecer essa evidência.

## 14. Contrato de desenvolvimento e aprendizagem

- **Modo:** desenvolvimento colaborativo, orientado por especificações.
- **Participação do desenvolvedor:** implementação humana com auxílio sob demanda; a IA orienta, explica e revisa.
- **Nível de assistência preferido:** [se definido; senão, guiado como preferência inicial proposta]
- **Conhecimentos ou tecnologias que desejo aprofundar:** [objetivos educacionais discutidos]
- **Conhecimentos que já possuo:** [somente informações declaradas ou evidências observáveis; não presumir domínio]
- **Preferências de explicação:** [preferências discutidas]
- **Partes nas quais desejo assistência direta:** [se definido]
- **Restrições permanentes:** sem implementação autônoma, provas, quizzes, desafios de perguntas, aulas longas antes de tarefas, explicações repetitivas ou bloqueios por lacunas educacionais.
- **Revisão:** apontar problemas concretos, explicar impacto e orientar correções; não modificar o código automaticamente.
- **Aprendizagem:** contextual, breve por padrão, aprofundada quando solicitada; recuperar lições anteriores sem repeti-las desnecessariamente.

## 15. Lacunas, ambiguidades, conflitos e riscos

### 15.1 Questões ainda não resolvidas

| ID | Questão / lacuna | Por que importa | Impacto | Alternativas discutidas, se houver |
|---|---|---|---|---|
| Q-001 | [questão] | [motivo] | [requisito, arquitetura, dados etc.] | [alternativas] |

### 15.2 Conflitos e informações insuficientes

[Descreva divergências, decisões incompatíveis e informações que não podem ser determinadas a partir da conversa.]

### 15.3 Riscos e restrições conhecidos

| Risco / restrição | Impacto possível | Mitigação discutida | Estado |
|---|---|---|---|
| [risco] | [impacto] | [mitigação] | [estado] |

## 16. Registro de decisões

| ID | Decisão ou proposta | Justificativa | Estado | Alternativas / decisão substituída | Origem |
|---|---|---|---|---|---|
| DEC-001 | [decisão] | [motivo] | [estado] | [alternativas] | [referência à conversa] |

Inclua decisões de produto, arquitetura, stack e processo. Preserve alternativas rejeitadas relevantes para não reintroduzi-las como escolhas aprovadas.

## 17. Referências e contexto complementar

- [Links, documentos, imagens, diagramas e exemplos mencionados.]
- [Trechos relevantes da conversa cuja nuance não foi preservada nas seções anteriores.]
- [Códigos e contratos já acordados, quando indispensáveis como referência.]

### Síntese para o Spec Kit Guided

[Resuma o que está suficientemente definido para iniciar a especificação, o que precisa de esclarecimento e quais decisões devem ser preservadas no planejamento. Não declare o projeto pronto para implementação se ainda houver pendências materiais.]
