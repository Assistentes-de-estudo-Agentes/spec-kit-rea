# Roteiro de apresentação — Spec Kit Guided v0.2.0

Este roteiro pode ser usado para apresentar o repositório a uma pessoa que nunca utilizou o Spec Kit ou uma ferramenta de desenvolvimento orientado por especificações. A demonstração é sugerida; os resultados efetivos dependem do modelo conectado e do código implementado durante a apresentação.

## 1. Abertura: o problema

**O que dizer:**

> Quando utilizamos inteligência artificial para programar, é comum começar com uma ideia e pedir que ela construa tudo. O código pode até funcionar, mas nem sempre sabemos por que determinadas decisões foram tomadas, como as partes se relacionam ou como continuar o desenvolvimento. O Spec Kit Guided foi criado para organizar esse processo sem retirar do desenvolvedor a responsabilidade pela construção do software.

Mostre o repositório e explique que a ferramenta é uma adaptação experimental do GitHub Spec Kit, com uma extensão local do VS Code. O código original foi preservado; a nova camada organiza o fluxo colaborativo.

## 2. Explique a metodologia em linguagem simples

**O que dizer:**

> Antes de construir, precisamos saber o que será construído. A ferramenta transforma uma conversa em documentos de engenharia, define as tarefas e acompanha a implementação. Ela automatiza a organização, não a programação autônoma. Eu escrevo o código, o tutor orienta, revisa e me ajuda a verificar se a implementação atende ao que foi combinado.

Mostre a sequência: conversa, Markdown, requisitos, arquitetura, tarefas, implementação, revisão e validação. Explique que não é necessário memorizar os comandos internos do Spec Kit.

## 3. Apresente a instalação

**O que mostrar:**

- A pasta extraída do repositório.
- O arquivo `guided/dist/spec-kit-guided-0.2.0.vsix`.
- A aba Extensões do VS Code e a opção Instalar do VSIX.
- O painel Spec Kit Guided na lateral esquerda.

**O que dizer:**

> Basta instalar o arquivo VSIX, abrir a extensão e conectar um modelo de IA disponível no VS Code. Não é preciso instalar a infraestrutura Python do Spec Kit para usar o painel. Precisaremos somente das ferramentas da linguagem com que vamos construir nosso software.

Se a extensão já estiver instalada, mostre como abrir o painel pela paleta (`Ctrl + Shift + P`, depois `Spec Kit Guided: Abrir painel`). Informe que a extensão local não é uma publicação oficial do GitHub ou do Marketplace.

## 4. Demonstre a entrada do projeto

Crie uma pasta de demonstração fora do repositório, por exemplo `C:\Projetos\CalculadoraDemo`. Abra essa pasta no VS Code, confie no workspace se apropriado e selecione-a também no painel Guided.

**O que dizer:**

> Primeiro, eu converso com o GPT sobre o programa que quero construir. No fim, posso enviar um template de contexto para que ele organize tudo que decidimos. Esse documento não precisa conter código nem uma lista pronta de tarefas. É o material de entrada do Spec Kit Guided.

Para uma apresentação curta, utilize um Markdown criado na hora:

```markdown
# Calculadora simples

Construir uma aplicação Python 3 que some e subtraia números inteiros.
Separar cada operação em uma função.
Rejeitar entradas que não sejam inteiros.
Utilizar unittest para os testes.
Não criar interface gráfica nesta versão.
```

Clique em **Abrir pasta para adicionar Markdown**, salve o arquivo como `project-context.md` na inbox e selecione **Conectar modelo de IA**. Confirme o envio ao provedor apenas se o documento estiver livre de informações confidenciais.

Mostre a análise inicial. Se não começar automaticamente, use **Analisar documentos**. Não invente uma contagem de requisitos ou perguntas: apresente aquilo que o modelo realmente retornar.

## 5. Mostre como a ideia se transforma em engenharia

Responda às perguntas de esclarecimento que aparecerem. Se nenhuma aparecer, explique que o contexto foi considerado suficiente para a próxima etapa.

Abra cada rascunho e apresente sua finalidade:

| Documento ou etapa | Explicação para o público |
| --- | --- |
| Constituição | As regras que seguiremos ao desenvolver. |
| Especificação | O que o programa precisa fazer. |
| Plano | Como vamos organizar a solução. |
| Tarefas | O trabalho dividido em partes menores. |
| Checklist e análise | A conferência de que os documentos estão coerentes. |

**O que dizer:**

> Nenhuma decisão importante precisa passar despercebida. Posso ler o rascunho, pedir um ajuste ou aprová-lo. Depois da aprovação, a extensão prepara a etapa seguinte. O código ainda não foi escrito: estamos preparando o trabalho.

Use **Aprovar e continuar** somente depois de revisar. Se a análise apontar lacunas bloqueantes, mostre como solicitar ajustes.

## 6. Demonstre o diferencial: aprender programando

Quando a primeira tarefa aparecer, leia seu objetivo. Escolha o modo Guiado ou Pistas e mostre a seção **Aprendizagem contextual**.

**O que dizer:**

> O tutor apresenta o que preciso fazer agora. Posso pedir uma explicação ou um exemplo, mas não sou obrigado a assistir a uma aula antes de começar. Se eu já conheço o assunto, sigo implementando normalmente.

Escreva a implementação da tarefa no editor, conforme o plano real. Para demonstrar a orientação, solicite algo como "Me explique a diferença entre validar a entrada e executar a operação" ou use **Explicar conceito**.

Mostre como a memória de lições, pistas graduais e explicações sob demanda podem ajudar. Se não houver lições registradas ainda, explique que elas surgem à medida que o desenvolvimento avança; não há perfil pré-preenchido.

## 7. Demonstre a revisão pedagógica

Salve os arquivos e clique em **Revisar meu código (selecionar arquivos)**. Escolha o código e os testes relacionados à tarefa e confirme o envio.

**O que dizer:**

> Agora o tutor compara o código que escrevi com a tarefa e as especificações. Se encontrar um problema, explica o motivo e as possíveis consequências. Ele não corrige os arquivos por conta própria. Posso fazer a correção, pedir uma pista ou solicitar um exemplo.

Se o parecer pedir mudanças, faça-as no editor e revise novamente. Se aprovar, siga para os testes. Não simule um erro como se fosse um resultado real; se quiser demonstrar uma falha deliberada, anuncie que ela foi introduzida para fins de demonstração.

## 8. Execute os testes do programa

Abra o terminal na pasta do projeto e execute os testes que você criou segundo a tarefa. Em um projeto Python que use unittest:

```powershell
python -m unittest discover -v
```

No Windows, `py -3 -m unittest discover -v` é uma alternativa quando o inicializador estiver instalado.

Mostre o resultado real, inclusive eventuais falhas. Se nenhum teste for encontrado, ajuste a descoberta ou execute o arquivo de testes correto. Quando o parecer de revisão permitir, cole a saída no painel e use **Enviar evidências**. Após aprovação da revisão e da validação, clique em **Aprovar tarefa e continuar**.

**O que dizer:**

> A ferramenta não executa os testes por mim. Eu os executo e apresento o resultado. Isso mantém o controle do processo nas minhas mãos, sem confundir uma explicação da IA com uma verificação real do software.

## 9. Mostre a continuidade

Abra a seção **Abrir artefatos aprovados** e mostre os arquivos do projeto. Se existir uma lição vinculada ao código, passe o mouse na linha correspondente. Mostre a memória de conceitos e o histórico de revisão quando tiverem sido gerados.

Explique que o estado fica em `.specify/guided/session.json`. É possível fechar e reabrir o workspace, conectar novamente o modelo e continuar a sessão. Novas conversas podem iniciar outra feature mediante confirmação, preservando os artefatos anteriores.

## 10. Conclua a apresentação

Se todas as tarefas da demonstração estiverem efetivamente aprovadas, mostre **Verificar convergência (selecionar arquivos)** e a conclusão do escopo, ou as novas tarefas propostas. Se não houver tempo ou a implementação estiver incompleta, explique a etapa sem alegar que foi concluída.

**O que dizer:**

> O Spec Kit Guided combina organização de engenharia com aprendizagem contextual. Ele não pretende substituir o programador nem transformar o desenvolvimento em um curso obrigatório. A proposta é ajudar a construir software real com especificações claras, decisões registradas, revisão técnica e conhecimento reaproveitável.

Encerre mostrando o README e o caminho do VSIX. Informe que a versão é experimental, que os testes automatizados utilizaram modelos e API do VS Code simulados e que a experiência com o modelo real depende do ambiente e da configuração utilizada.
