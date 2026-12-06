# Spec Kit Guided

**Desenvolvimento de software orientado por especificações, com tutoria e revisão de código.**

Versão 0.2.0 | Extensão local para Visual Studio Code | Licença MIT

O Spec Kit Guided é uma adaptação experimental do GitHub Spec Kit para quem deseja construir software com auxílio de inteligência artificial, sem deixar que ela implemente o projeto inteiro sozinha.

A ferramenta transforma uma conversa sobre o software em requisitos, arquitetura e tarefas de desenvolvimento. Depois, acompanha você durante a implementação, explica conceitos quando necessário e revisa o código que você escreve.

Você não precisa conhecer os comandos internos do Spec Kit para começar. O painel da extensão conduz o processo.

## Sumário

- [Como funciona](#como-funciona)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Primeiro projeto](#primeiro-projeto)
- [Desenvolvimento guiado](#desenvolvimento-guiado)
- [Aprendizagem contextual](#aprendizagem-contextual)
- [Comandos e controles](#comandos-e-controles)
- [Retomar ou evoluir um projeto](#retomar-ou-evoluir-um-projeto)
- [Estrutura de arquivos](#estrutura-de-arquivos)
- [Solução de problemas](#solução-de-problemas)
- [Privacidade, validação e limitações](#privacidade-validação-e-limitações)
- [Sobre o repositório](#sobre-o-repositório)

## Como funciona

O método utilizado é o Spec-Driven Development (SDD), ou desenvolvimento orientado por especificações. Antes de programar, você define o que o software deve fazer e como será organizado.

```text
Conversa com o GPT
        |
        v
Documento Markdown (.md)
        |
        v
Importação e esclarecimento de requisitos
        |
        v
Especificação, arquitetura e tarefas
        |
        v
Implementação guiada por um tutor
        |
        v
Revisão do código e validação técnica
        |
        v
Próxima tarefa ou conclusão do escopo
```

| Você | Spec Kit Guided |
| --- | --- |
| Define o que deseja construir. | Organiza os requisitos e identifica informações faltantes. |
| Aprova as decisões do projeto. | Prepara a especificação, o plano e as tarefas. |
| Escreve o código. | Orienta a implementação e explica decisões técnicas. |
| Executa os testes. | Revisa o código selecionado e avalia as evidências fornecidas. |
| Decide quando avançar. | Registra o progresso e recupera o contexto anterior. |

A organização dos documentos é automatizada. A implementação do software permanece sob seu controle: a extensão não escreve código da aplicação nem executa comandos de terminal em seu nome.

## Requisitos

- Visual Studio Code 1.100 ou superior.
- Um provedor de modelos compatível com a Language Model API do VS Code, como GitHub Copilot, configurado e autenticado.
- Permissão para instalar extensões locais e acessar uma pasta de projeto no computador.
- Conexão necessária ao provedor de IA escolhido.

Não é necessário instalar Python, Node.js, uv ou o CLI original do Spec Kit para utilizar a extensão instalada. Instale apenas as ferramentas exigidas pelo software que pretende desenvolver. Por exemplo, para criar um programa Python, você precisará do Python.

Uma assinatura do ChatGPT não concede automaticamente acesso ao GitHub Copilot. A disponibilidade dos modelos, cotas e possíveis custos dependem do provedor.

## Instalação

### Opção 1: instalação pela interface do VS Code (recomendada)

1. Baixe e extraia o ZIP completo do Spec Kit Guided.
2. Abra o Visual Studio Code.
3. Pressione `Ctrl + Shift + X` para abrir a seção Extensões.
4. Clique no menu de três pontos da seção Extensões.
5. Escolha **Instalar do VSIX...** (em inglês, **Install from VSIX...**).
6. Dentro da pasta extraída, selecione:

   ```text
   guided/dist/spec-kit-guided-0.2.0.vsix
   ```

7. Recarregue o VS Code, se solicitado.
8. Clique no ícone do Spec Kit Guided na barra lateral esquerda.

O VSIX é o arquivo instalável da extensão. Ele é local, não está publicado nem assinado pelo Marketplace; instale-o apenas se confiar na origem do código.

### Opção 2: instalação pelo terminal

Se preferir utilizar o PowerShell, abra o terminal na raiz da pasta extraída, onde existe o diretório `guided`, e execute:

```powershell
code --install-extension ".\guided\dist\spec-kit-guided-0.2.0.vsix"
```

Para conferir se a extensão está instalada:

```powershell
code --list-extensions --show-versions | Select-String "local-guided.spec-kit-guided"
```

O comando `code` precisa estar disponível no PATH. Caso não esteja, utilize a instalação pela interface.

## Primeiro projeto

### 1. Escolha a pasta onde o software será desenvolvido

Crie uma pasta vazia ou utilize uma pasta com um projeto existente. Por exemplo, `C:\Projetos\MinhaCalculadora`.

No VS Code, use **Arquivo > Abrir Pasta** e selecione essa pasta. Se necessário, autorize a confiança do workspace somente se conhecer seu conteúdo.

Abra o painel do Spec Kit Guided e clique em **Selecionar pasta do projeto**. Selecione a mesma pasta.

A pasta do projeto não precisa ser a pasta onde você extraiu o Spec Kit Guided. A mesma extensão pode ser utilizada em diferentes projetos locais.

### 2. Converse com o GPT sobre o software

Discuta livremente a ideia, as funcionalidades, as tecnologias, as regras de negócio e a arquitetura. Você não precisa escrever uma especificação formal nessa conversa.

Ao terminar, se possuir o arquivo `Template-Contexto-Spec-Kit-Guided.md`, anexe-o ao GPT e envie a seguinte instrução:

> Preencha o template anexado com tudo que discutimos sobre este software. Preserve as decisões confirmadas, as alternativas rejeitadas, as justificativas e as informações pendentes. Não invente detalhes nem faça novas perguntas agora. Entregue o resultado em um arquivo chamado project-context.md.

O template é opcional e distribuído separadamente. Também é possível criar um Markdown livre ou solicitar um resumo completo da conversa.

### 3. Coloque o Markdown na pasta de entrada

No painel, clique em **Abrir pasta para adicionar Markdown**. Copie o documento preenchido para:

```text
MinhaCalculadora/
└── .specify/
    └── inbox/
        └── project-context.md
```

Markdown é um arquivo de texto com extensão `.md`. Você pode usar qualquer nome para o arquivo e adicionar mais de um documento. Não coloque o template vazio nessa pasta, nem credenciais ou informações confidenciais.

### 4. Conecte o modelo de IA

Clique em **Conectar modelo de IA**, escolha um dos modelos disponíveis e confirme o envio das informações ao provedor.

Quando existir um Markdown na pasta e o modelo estiver conectado, a primeira análise começa automaticamente. Se não começar, clique em **Atualizar lista** ou **Analisar documentos**.

### 5. Responda às perguntas de esclarecimento

O assistente interpreta o documento e apresenta um resumo do projeto. Se encontrar lacunas relevantes, fará perguntas individuais sobre os requisitos. Responda pelo campo de mensagem e clique em **Responder**.

Não é um teste de conhecimento. São perguntas sobre o que o software precisa fazer. Se não existirem lacunas, o fluxo segue para a especificação.

### 6. Revise os documentos gerados

O Spec Kit Guided apresenta rascunhos em etapas. Expanda as seções para ler o conteúdo e clique em **Aprovar e continuar** quando estiver satisfeito. Para solicitar mudanças, escreva no campo de mensagem e clique em **Enviar ajustes**.

| Etapa | O que será preparado |
| --- | --- |
| Constitution | Princípios e regras de engenharia do projeto. |
| Specify | Funcionalidades, requisitos e critérios de aceitação. |
| Plan | Arquitetura, tecnologias, dados e contratos. |
| Tasks | Lista de tarefas, dependências e critérios de conclusão. |
| Checklist e Analyze | Verificação da qualidade e consistência dos documentos. |

A extensão salva os artefatos aprovados. Se a análise detectar uma lacuna técnica bloqueante, solicite ajustes antes de iniciar a implementação.

## Desenvolvimento guiado

Quando os documentos estiverem aprovados, o painel apresenta a primeira tarefa elegível, com orientação relacionada ao contexto do projeto.

1. Leia o objetivo, os arquivos envolvidos e os critérios de aceitação da tarefa.
2. Escreva o código no editor do VS Code. Converse com o tutor quando precisar de ajuda.
3. Salve os arquivos e clique em **Revisar meu código (selecionar arquivos)**. Selecione os arquivos relacionados à tarefa e confirme o envio.
4. Leia o parecer técnico. Se forem necessárias mudanças, faça as correções e solicite outra revisão.
5. Depois que a revisão for aprovada, execute os testes do seu software e cole os resultados no campo de mensagem. Clique em **Enviar evidências**.
6. Quando revisão e validação forem aprovadas, clique em **Aprovar tarefa e continuar**.

A tarefa seguinte será selecionada conforme as dependências. O modelo não recebe acesso automático a todo o código do projeto; selecione os arquivos necessários para a revisão.

### Exemplo simples: uma calculadora em Python

Para experimentar o fluxo, você pode criar um documento `project-context.md` com este conteúdo:

```markdown
# Calculadora simples

Quero criar um programa em Python 3 para somar e subtrair
números inteiros.

A aplicação deve possuir funções separadas para cada operação,
rejeitar entradas que não sejam inteiros e ter testes com unittest.
Não é necessário criar uma interface gráfica.

Quero participar da implementação, com orientação quando precisar.
```

Após importar o arquivo, responda às eventuais lacunas e aprove os documentos. Implemente as funções e os testes conforme o plano efetivamente gerado. Se tiver dúvidas, escreva, por exemplo, "Me explique como separar as operações em funções" ou "Me ajude a entender este erro".

Se os testes estiverem em arquivos reconhecidos pelo `unittest`, você pode executá-los no terminal da pasta do projeto:

```powershell
python --version
python -m unittest discover -v
```

No Windows, caso utilize o inicializador `py`:

```powershell
py -3 -m unittest discover -v
```

Esses são comandos do Python, não do Spec Kit Guided. Confira se os testes esperados foram realmente descobertos; zero testes executados não é evidência de validação. Copie a saída real para o painel na etapa de validação. Não é necessário criar a calculadora para usar a ferramenta em outros projetos.

### Convergência e conclusão

Após todas as tarefas serem aprovadas, clique em **Verificar convergência (selecionar arquivos)** e selecione os arquivos representativos do escopo.

A convergência compara as especificações com a implementação apresentada. O tutor pode sugerir tarefas adicionais. Você decide se irá aceitá-las ou, quando o parecer permitir, clicar em **Aprovar encerramento**.

A aprovação indica que o escopo avaliado foi aceito, não uma garantia formal de que todo o software esteja livre de erros.

## Aprendizagem contextual

Você aprende durante a construção, sem precisar realizar provas, questionários, desafios de perguntas ou aulas obrigatórias. Uma lacuna de conhecimento nunca impede o avanço de uma tarefa; problemas técnicos, por outro lado, precisam ser tratados.

No seletor de assistência, escolha a forma de colaboração:

| Modo | Como o tutor ajuda |
| --- | --- |
| Independente | Apresenta a tarefa e revisa o que você implementou. |
| Pistas | Oferece orientações graduais sem antecipar toda a solução. |
| Guiado | Explica estratégias, conceitos e exemplos pertinentes. |
| Pair programming | Discute a implementação com você, por meio da conversa. |
| Assistência direta | Apresenta soluções e exemplos de código em texto, quando solicitados. |

Abra também a seção **Aprendizagem contextual**. Nela é possível escolher a profundidade das explicações (adaptativa, breve, somente sob demanda ou aprofundada quando solicitada), controlar o registro de lições e consultar referências, conceitos e dificuldades anteriores.

A memória educacional recupera lições relevantes para evitar explicações repetitivas. Quando uma revisão produzir uma lição vinculada validamente ao código, passe o mouse sobre a linha correspondente para consultá-la. Se o arquivo mudar, solicite nova revisão para atualizar a vinculação.

## Comandos e controles

O modo Guided não exige comandos como `/speckit-specify`, `/speckit-plan` ou `/speckit-implement`. Essas capacidades são representadas pelo fluxo do painel. A extensão usa as referências metodológicas originais, não invoca cada comando original diretamente.

### Atalhos do VS Code

| Atalho no Windows | Finalidade |
| --- | --- |
| `Ctrl + Shift + X` | Abrir a seção Extensões. |
| `Ctrl + Shift + P` | Abrir a paleta de comandos. |
| `Ctrl + S` | Salvar o arquivo em edição. |
| `Ctrl + J` | Mostrar ou ocultar o painel inferior, que contém o terminal. |

Na paleta de comandos, procure por `Spec Kit Guided: Abrir painel`. Esse é o comando registrado pela extensão.

### Controles do painel

| Controle | Finalidade |
| --- | --- |
| Selecionar pasta do projeto | Vincular um diretório local. |
| Conectar modelo de IA | Selecionar e autorizar um modelo. |
| Abrir pasta para adicionar Markdown | Abrir o diretório de entrada. |
| Atualizar lista / Analisar documentos | Atualizar a entrada ou iniciar sua análise. |
| Responder | Esclarecer um requisito. |
| Enviar ajustes | Solicitar alteração do rascunho atual. |
| Aprovar e continuar | Aceitar documentos e avançar no planejamento. |
| Conversar | Pedir auxílio durante a implementação. |
| Revisar meu código (selecionar arquivos) | Enviar arquivos para revisão. |
| Enviar evidências | Informar resultados de testes ou verificações manuais. |
| Aprovar tarefa e continuar | Concluir a tarefa validada. |
| Verificar convergência (selecionar arquivos) | Comparar a implementação apresentada com as especificações. |
| Retomar etapa | Recuperar certas etapas interrompidas. |

Os controles mudam conforme a etapa. Durante o planejamento, utilize **Enviar ajustes**; durante a implementação, utilize **Conversar** ou os recursos da seção educacional. Estes últimos incluem **Pedir próxima pista**, **Explicar conceito**, **Entender arquitetura**, **Investigar erro**, **Ver exemplo** e **Consultar referências**. Escreva o assunto ou erro no campo de mensagem antes de acionar um recurso, quando necessário.

## Retomar ou evoluir um projeto

Para continuar outro dia, abra o mesmo workspace no VS Code, abra o painel e conecte novamente o modelo. O estado permanece registrado localmente. Se for necessário, use **Retomar etapa**.

Para evoluir o produto com outra conversa, adicione ou atualize os documentos da inbox. Após a primeira importação, a extensão detecta alterações e oferece **Analisar como nova feature**. Esse comando pede confirmação e inicia um novo ciclo de especificação, preservando os artefatos anteriores. Ele não atualiza automaticamente os requisitos existentes nem transfere tarefas em andamento. Prefira finalizar a feature atual antes de iniciar outra.

Faça backup de `.specify/guided/` e `specs/` antes de atualizar a extensão. Não utilize duas janelas simultaneamente para a mesma sessão.

## Estrutura de arquivos

Após o início e as aprovações das etapas, o projeto terá uma estrutura semelhante a esta:

```text
SeuProjeto/
├── .specify/
│   ├── inbox/
│   │   └── project-context.md
│   └── guided/
│       ├── session.json
│       ├── context.md
│       ├── constitution.md
│       └── learning-log.md
├── specs/
│   └── 001-guided/
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── contracts/
│       ├── quickstart.md
│       ├── tasks.md
│       ├── checklists/
│       ├── analysis.md
│       ├── reviews/
│       └── convergence.md
└── ... seus arquivos de código e testes
```

A numeração da feature depende das pastas existentes. Os arquivos são criados à medida que as etapas são aprovadas. A memória educacional estruturada fica dentro de `session.json`; `learning-log.md` registra conceitos praticados após aprovação de tarefas.

Não edite diretamente os artefatos gerenciados para alterar o planejamento: utilize o painel para solicitar ajustes. A extensão protege arquivos existentes que não criou e recusa sobrescrever artefatos gerenciados alterados externamente.

## Solução de problemas

| Problema | O que fazer |
| --- | --- |
| Não encontro o painel. | Confira a instalação, recarregue o VS Code e procure `Spec Kit Guided: Abrir painel` na paleta. |
| Nenhum modelo disponível. | Configure e autentique um provedor compatível, como Copilot. Confira sua cota e permissões. |
| O diretório não é aceito. | Escolha uma pasta local e confira a confiança do workspace. |
| O Markdown não foi analisado. | Confira a extensão `.md`, a pasta `.specify/inbox/` e a conexão do modelo. Atualize a lista ou inicie a análise pelo botão. |
| O contexto é grande demais. | Divida o escopo ou escolha um modelo com janela de contexto maior. |
| A resposta da IA falhou. | Leia a mensagem de erro e tente a ação novamente; use Retomar etapa quando disponível. |
| Não consigo aprovar a tarefa. | Verifique se a revisão e a validação foram aprovadas. Se alterou o código revisado, solicite nova revisão. |
| A lição não aparece ao passar o mouse. | Confira a configuração de aprendizagem e se existe uma âncora válida para o arquivo. Após editar, solicite nova revisão. |

## Privacidade, validação e limitações

A extensão envia ao provedor escolhido documentos da inbox, um inventário limitado dos nomes de arquivos, contexto da sessão e memória relevante, além dos arquivos selecionados para revisão ou convergência. Não inclua senhas, tokens, chaves ou dados confidenciais. Revise o estado local antes de versioná-lo ou compartilhá-lo.

Limites da versão: documentos Markdown em UTF-8 de até 1 MiB por arquivo e 2 MiB no total; revisões de até 20 arquivos, 128 KiB por arquivo e 512 KiB no total. O modelo pode impor limites menores. Não há pesquisa web automática, RAG vetorial ou visualizador gráfico de conceitos; as referências e relações conceituais são apresentadas no painel.

A qualidade da tutoria e da revisão depende do modelo. A prevenção de repetições usa memória e deduplicação textual, mas não garante que o modelo nunca repita uma explicação. Os testes do seu software são executados por você; a extensão não autentica a saída que recebe.

A versão 0.2.0 foi validada com testes automatizados usando API do VS Code e respostas de IA simuladas. A integração com um provedor real no Windows ainda precisa de validação no ambiente do usuário. A distribuição limpa não contém os projetos, testes ou relatórios de demonstração criados para o Guided.

## Sobre o repositório

O código-fonte original do GitHub Spec Kit foi preservado, incluindo seus scripts e testes nativos. A extensão Guided é uma camada experimental e não oficial, localizada em `guided/extension/`. O modo guiado não aciona os workflows autônomos originais. Evite executar o comando original de implementação ou workflows headless no mesmo projeto se desejar manter a construção colaborativa.

- Extensão instalável: `guided/dist/spec-kit-guided-0.2.0.vsix`
- Guia técnico complementar: [guided/README-PT-BR.md](guided/README-PT-BR.md)
- Licença: [LICENSE](LICENSE)

O objetivo é simples: transformar suas ideias em um plano de engenharia e ajudá-lo a construir o software, aprendendo no momento em que o conhecimento é necessário.
