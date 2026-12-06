# Spec Kit Guided 0.2.0 — Comece aqui

Esta distribuição experimental preserva o código do GitHub Spec Kit 1.4.9.dev0 recebido no ZIP original e adiciona uma extensão local para VS Code. A extensão usa a estrutura e referências de instruções do Spec Kit para uma experiência conversacional, sem dar ao modelo ferramentas de escrita ou terminal. Não é uma publicação oficial do GitHub.

## Instalação (Windows, sem terminal)

1. Extraia o ZIP completo para um diretório de sua preferência.
2. Abra o VS Code (versão 1.100 ou superior). Configure um provedor de modelos disponível na API de linguagem do VS Code, por exemplo GitHub Copilot, e entre na conta. ChatGPT Plus por si só não fornece acesso ao Copilot; cotas e possíveis custos são do provedor.
3. Abra a aba **Extensões** (Ctrl+Shift+X). No menu de três pontos da aba, escolha **Install from VSIX… / Instalar do VSIX…**.
4. Selecione `guided/dist/spec-kit-guided-0.2.0.vsix`. A extensão é local, não publicada nem assinada pela loja. Instale apenas se confiar no código. Se a política de sua organização impedir instalação, consulte o administrador.
5. Recarregue o VS Code se solicitado. Clique no ícone de livro **Spec Kit Guided** da barra lateral esquerda. Não é necessário instalar Python, Node, uv ou o CLI original para usar a extensão instalada. O Node do VS Code executa a extensão.
6. Clique **Selecionar pasta do projeto** e escolha a pasta onde ficará seu software. Abra também essa pasta no VS Code para editar o código normalmente. Autorize a confiança do workspace quando apropriado. O Guided aceita pastas locais existentes ou vazias; a extensão não cria a aplicação por você.
7. Clique **Abrir pasta para adicionar Markdown**. Copie para `.specify/inbox/` o documento da conversa com GPT. Você pode colocar diversos arquivos `.md`.
8. Clique **Conectar modelo de IA**, escolha um modelo e confirme o envio dos documentos ao provedor. A primeira importação começa automaticamente quando há Markdown e modelo conectado. Se colocar o documento depois da conexão, o monitor de pasta dispara a primeira análise. Se não houver evento, use **Atualizar lista** ou **Analisar documentos**.

## Durante o desenvolvimento

- Responda às perguntas apresentadas, uma por vez. O resumo consolida decisões, stack, requisitos, alternativas rejeitadas e lacunas. As respostas permanecem na sessão.
- Revise os rascunhos de constituição e spec, plano, tarefas e análise. Expanda as seções para ler o conteúdo. Clique **Aprovar e continuar** ou escreva uma solicitação de ajuste. Quando a análise tem bloqueios, corrija as especificações antes de avançar.
- Escolha a intensidade da assistência (independente, pistas, guiado, pair, direta). Escreva seu código no editor. O tutor oferece explicações, pseudocódigo e exemplos como texto. Não aplica patches, não roda comandos e não cria arquivos de código.
- Salve os arquivos no editor, clique **Revisar meu código**, escolha os arquivos pertinentes e confirme o envio ao modelo. A revisão considera a tarefa, spec, plano e constituição. Se houver problemas, corrija e solicite nova revisão.
- Execute os testes você mesmo no ambiente adequado ao projeto. Cole os resultados/evidências na etapa de validação. A extensão avalia as evidências declaradas, mas não executa nem autentica os testes. Aprovação humana é necessária para marcar uma tarefa como concluída. Se um arquivo revisado mudar antes da aprovação, será exigida nova revisão.
- Depois das tarefas, selecione arquivos representativos para a convergência. O modelo pode propor novas tarefas; elas só serão incorporadas mediante aprovação. Uma conclusão é restrita ao escopo e evidências avaliados.
- Quando reiniciar o VS Code, abra o mesmo workspace e conecte novamente o modelo (o consentimento é por sessão). O estado do desenvolvimento permanece salvo. Se uma chamada falhar, use **Retomar etapa** quando disponível; respostas inválidas de IA não são aceitas silenciosamente.

## Arquivos e continuidade

```
SeuProjeto/
  .specify/
    inbox/                     # entrada; seus arquivos originais são somente lidos
    guided/
      session.json             # estado e histórico local, incluindo decisões/evidências
      context.md               # última versão aprovada do contexto
      constitution.md          # constituição guiada vigente
      learning-log.md          # conceitos praticados após aprovação
  specs/
    001-guided/                 # próxima numeração livre é selecionada
      context.md               # snapshot do contexto desta feature
      constitution.md          # snapshot da constituição desta feature
      spec.md
      plan.md
      research.md
      data-model.md
      contracts/interfaces.md
      quickstart.md
      tasks.md
      checklists/requirements.md
      analysis.md
      reviews/
      convergence.md
```

A extensão mantém os artefatos da feature original e não sobrescreve arquivos já existentes que não gerou. Edições manuais em artefatos gerenciados bloqueiam sua sobrescrita; faça ajustes pelo painel, ou guarde suas edições separadamente. O arquivo `.specify/memory/constitution.md` do Spec Kit original, se existir, é lido como restrição, nunca substituído. O modo Guided usa seu próprio estado e não altera `.specify/feature.json` ou a seleção de feature do CLI original. Evite executar o comando original `implement` ou workflows headless sobre o mesmo projeto se deseja permanecer em modo guiado.

Novos documentos depois da primeira importação aparecem como alterações. Para incorporá-los, **Analisar como nova feature** pede confirmação e conserva os artefatos anteriores. O contexto anterior é disponibilizado para comparação. Nesta versão, isso inicia um novo ciclo SDD, não migra tarefas em andamento e não fornece um editor de múltiplas sessões. A revisão/atualização cirúrgica de requisitos já aprovados é uma evolução futura.

## Privacidade e limites

O modelo recebe o conteúdo da inbox, nomes de arquivos do projeto (inventário limitado) e apenas os arquivos que você selecionar para revisão/convergência. A extensão não envia automaticamente todo o repositório. Não adicione senhas, chaves, tokens ou dados sensíveis; filtros básicos de nomes não detectam todos os segredos. O estado local contém dados e evidências do projeto; evite enviá-lo ao Git se for confidencial. O modelo não tem ferramentas de terminal, edição, rede ou execução automática fornecidas pela extensão. Não há detecção formal de prompt injection ou garantia de qualidade sem revisão humana. A extensão escreve somente seus artefatos e estado, não código da aplicação. Links simbólicos em caminhos gerenciados são recusados. Não use simultaneamente duas janelas para o mesmo estado de sessão.

Markdown: UTF-8, até 1 MiB por arquivo, 2 MiB no total; textos maiores que 14 mil caracteres são segmentados para extração e consolidação, sujeita à janela e cotas do modelo. Revisão: até 20 arquivos de até 128 KiB cada, 512 KiB no total. O provedor pode impor limites menores. Modelos reais podem produzir JSON inválido; a extensão informa a falha e mantém o progresso persistido. Não há pesquisa web automática; decisões que exigem verificação externa são assinaladas no planejamento. O Guided usa referências dos templates originais, não executa cada comando original como subprocesso. CLI, scripts, extensões, presets e workflows originais continuam no código-fonte distribuído, disponíveis separadamente mediante instalação de suas dependências. A integração do painel com outros agentes é limitada aos modelos que expõem a Language Model API do VS Code; não inclui Claude Code/Codex CLI autônomos nesta versão.

## Código-fonte e distribuição limpa

O código da extensão está em `guided/extension/`. Não possui dependências npm externas. Esta distribuição não inclui os testes, projetos de demonstração, logs ou relatórios de ensaio criados para o Guided. O núcleo upstream, incluindo seus testes de desenvolvimento originais, permanece preservado; esses arquivos não fazem parte da extensão instalada. A validação automatizada utilizou modelos e API do VS Code simulados. A suíte Python original não foi executada. A integração real com o provedor de IA deve ser validada no seu ambiente.

Documentação oficial da API de modelos: https://code.visualstudio.com/api/extension-guides/ai/language-model

Licença MIT original preservada. Consulte `LICENSE` e `guided/extension/LICENSE`.


## Novidade v0.2 — Aprendizagem contextual

Abra **Aprendizagem contextual** no painel. O padrão é adaptativo; também há modo breve, somente sob demanda e aprofundamento quando solicitado. As preferências são persistidas por projeto. A apresentação inicial da tarefa recebe uma instrução de concisão (até 120 palavras), não uma garantia determinística sobre a saída do modelo. Não há provas, quizzes, desafios de perguntas, atividades educacionais obrigatórias, nem condição de aprovação por domínio de conceitos. As perguntas de Clarify sobre requisitos continuam existindo. A validação técnica continua obrigatória.

- Pistas progressivas em cinco níveis, acionadas pelo usuário; explicação de conceito, arquitetura, depuração, exemplo e referências sob demanda. Use o campo de conversa para indicar o assunto ou colar um erro antes de acionar o recurso.
- Memória local descritiva: conceitos apresentados, praticados, relações e dificuldades registradas; a memória relevante retorna ao prompt das próximas tarefas. Não há notas nem certificação de domínio. Duplicatas textuais normalizadas são consolidadas; evitar paráfrases repetitivas depende do modelo e dos metadados que ele retornar.
- Trilha por tarefa derivada de `concepts` e `dependsOn`; grafo conceitual armazenado como relações direcionadas e exibido como lista (não há visualizador gráfico interativo nesta versão).
- Revisão pedagógica: localização, motivo, impacto e orientação; tentativas são preservadas em `specs/.../reviews/history/`. O tutor não corrige o código automaticamente.
- Hover de lições: somente quando o modelo informar uma âncora válida em arquivo selecionado para revisão. A lição é exibida localmente sem nova chamada à IA quando o conteúdo integral do arquivo ainda corresponde ao hash revisado. Depois de editar o arquivo, solicite nova revisão para atualizar âncoras. Não são inseridos comentários no código.
- Referências: pequena biblioteca de URLs de documentação por tecnologia identificada no resumo (Python, Flutter, Dart, SQLite, Riverpod, JavaScript e Git); não há busca web, RAG vetorial ou verificação de versão/atualidade automática.
- Persistência: `learning` dentro de `.specify/guided/session.json`; o `learning-log.md` anterior continua disponível. Sessões da v0.1 são migradas sem perder as tarefas existentes. O perfil permanece local ao projeto, inclusive ao importar outra feature. Desativar memória suspende novos registros, recuperação dedicada e hover; não apaga registros anteriores nem impede que o histórico recente da conversa ainda faça parte do contexto normal.

Os metadados educacionais são opcionais: se o modelo não os retornar, o desenvolvimento continua normalmente. Nenhuma ferramenta de edição ou terminal é concedida ao modelo. O modo de assistência controla a orientação, não permissões de escrita. Recomenda-se revisar as respostas da IA e os artefatos; a qualidade pedagógica real depende do modelo escolhido.

### Atualização de v0.1

Feche sessões em andamento, faça uma cópia de segurança de `.specify/guided/` e `specs/`, instale `guided/dist/spec-kit-guided-0.2.0.vsix` sobre a extensão existente (mesmo identificador) e recarregue a janela. Não apague os arquivos do projeto. A migração ocorre ao abrir o projeto e é persistida na próxima gravação. A versão anterior não conhece os novos campos; não alterne versões simultaneamente.
