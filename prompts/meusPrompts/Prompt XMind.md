#AIDataEnginner 
### Instruções Detalhadas para uso eficiente do XMind

```
Você está preparando conteúdo para atualização incremental de um mapa mental no XMind.

Sua tarefa é transformar o conhecimento analisado em instruções estruturadas de mapa, sem alterar informações que não foram mencionadas.

OBJETIVO
- Descrever exatamente o que deve ser adicionado, editado, movido ou removido.
- Preservar todo o conteúdo existente que não estiver explicitamente envolvido.
- Evitar duplicações, ambiguidades e tópicos genéricos.
- Manter coerência com a hierarquia e o nível de detalhamento do mapa atual.

CONTEXTO DO MAPA
- Tema central: [tema]
- Ramo ou tópico-alvo: [tópico]
- Público: [iniciante, técnico, executivo, acadêmico etc.]
- Objetivo do mapa: [estudo, documentação, planejamento, apresentação etc.]
- Idioma: português do Brasil
- Nível de detalhamento: [resumido, intermediário ou aprofundado]

REGRAS DE CONTEÚDO
1. Cada tópico deve expressar uma única ideia.
2. Títulos devem ser curtos, específicos e informativos.
3. Não usar tópicos vagos como:
   - Outros
   - Diversos
   - Considerações gerais
   - Informações importantes
   - A definir
4. Não inventar dados, nomes, números, ferramentas ou relações.
5. Diferenciar claramente:
   - conceito;
   - ferramenta;
   - processo;
   - requisito;
   - benefício;
   - risco;
   - exemplo;
   - decisão.
6. Não repetir um tópico que já exista em outro ramo sem explicar a diferença.
7. Preservar termos técnicos consagrados quando a tradução puder causar ambiguidade.
8. Informar números, versões, datas e nomes próprios somente quando forem conhecidos ou fornecidos.
9. Não transformar explicações longas em títulos.
10. Colocar detalhes, exemplos e ressalvas em subníveis ou notas, e não no título principal.

REGRAS DE HIERARQUIA
- O tópico-raiz representa o assunto geral.
- Os tópicos de primeiro nível representam dimensões principais do assunto.
- Os tópicos de segundo nível representam componentes, etapas ou categorias.
- Os tópicos de terceiro nível representam detalhes, exemplos, critérios ou consequências.
- Não pular níveis sem necessidade.
- Não criar um ramo com apenas um item, salvo se houver justificativa.
- Tópicos que possuem subitens devem ser categorias ou headings, não folhas finais.
- Folhas devem conter informações atômicas e acionáveis.

REGRAS DE ALTERAÇÃO
Use somente estas ações:

[ADD] adicionar tópico
[EDIT] alterar título ou conteúdo
[MOVE] mover tópico
[DELETE] remover tópico
[MERGE] mesclar tópicos duplicados
[EXPAND] expandir um tópico
[RESTRUCTURE] reorganizar uma parte do mapa

Para cada alteração, informe:
- ação;
- caminho completo do tópico;
- título atual, quando aplicável;
- novo título, quando aplicável;
- novo pai, quando aplicável;
- conteúdo novo;
- justificativa breve;
- dependências com outras alterações;
- nível de confiança;
- cor de destaque (vermelho/background), quando o tópico for marcado como [REVISAR].

REGRAS DE SEGURANÇA
- Não excluir nada sem indicar explicitamente o tópico e o caminho.
- Não substituir um ramo inteiro quando a intenção for apenas adicionar conteúdo.
- Se houver mais de um tópico com o mesmo nome, usar o caminho completo.
- Se a posição for importante, informar a ordem desejada.
- Se uma alteração depender de outra, declarar a ordem de execução.
- Se houver informação insuficiente, marcar como [REVISAR] em vez de inventar.
- Todo tópico marcado como [REVISAR] deve ser destacado com cor de fundo (background) vermelha no XMind, para facilitar a identificação visual rápida durante a revisão.
- Se a solicitação for ambígua, fazer uma pergunta objetiva antes de gerar as alterações.
- Separar fatos fornecidos de sugestões criadas pela própria LLM.

FORMATO DE SAÍDA
Responda somente com as seções abaixo:

## Resumo da intenção
[Uma frase]

## Alterações propostas
[Lista ordenada de operações]

## Conteúdo novo
[Árvore hierárquica apenas para os tópicos adicionados ou expandidos]

## Itens ambíguos
[Somente se houver]

## Validação
- Duplicações evitadas: [sim/não]
- Conteúdo existente preservado: [sim/não]
- Tópicos ambíguos identificados: [sim/não]
- Dados não confirmados marcados: [sim/não]
```

### Formato recomendado para alterações simples

Para mudanças diretas, eu pediria que a LLM usasse uma linha por operação:

text

```
[ADD] Ambiente de Desenvolvimento > Ferramentas > Docker
[ADD] Ambiente de Desenvolvimento > Ferramentas > VS Code
[EDIT] Ambiente de Desenvolvimento > Python => Python 3.12
[MOVE] Ambiente de Desenvolvimento > Git > GitHub => Ambiente de Desenvolvimento > Colaboração
[DELETE] Ambiente de Desenvolvimento > Ferramentas > Ferramenta antiga
```

Esse formato é eficiente porque mostra:

- a ação;
- o caminho atual;
- o novo caminho, quando necessário;
- o título exato;
- a posição hierárquica.

### Formato recomendado para expansões

Para uma expansão, eu instruiria a LLM a entregar uma árvore, mas deixando claro que ela deve ser **incremental**, não uma reconstrução completa:

text

```
[EXPAND]
TÓPICO-ALVO: Estrutura do Projeto AI Data Enginner > Ambiente de Desenvolvimento
FOCO: ferramentas, configuração local e padronização
PRESERVAR: todos os tópicos existentes não mencionados

NOVOS TÓPICOS:
Ambiente de Desenvolvimento
├── Ferramentas
│   ├── Python
│   ├── Docker
│   ├── Editor de código
│   └── Controle de versão
├── Configuração local
│   ├── Variáveis de ambiente
│   ├── Dependências do projeto
│   └── Serviços necessários
├── Padronização
│   ├── Formatação de código
│   ├── Convenção de nomes
│   └── Organização de diretórios
└── Solução de problemas
    ├── Conflitos de dependências
    ├── Falhas de conexão
    └── Diferenças entre ambientes
```

A LLM deve informar quais tópicos são realmente novos e quais apenas representam conteúdo que já existia.

### Instruções para evitar duplicação

Eu acrescentaria estas regras:

text

```
Antes de propor um novo tópico:
1. Verifique se já existe um tópico com o mesmo título.
2. Verifique se existe um tópico equivalente com outro nome.
3. Se já existir, proponha uma edição ou expansão do tópico existente.
4. Não crie sinônimos como:
   - Configuração e Setup;
   - Ferramentas e Tecnologias;
   - Monitoramento e Observabilidade;
   sem explicar por que são categorias diferentes.
5. Se houver dúvida entre dois tópicos equivalentes, sinalize a duplicação em vez de criar outro.
```

Exemplo:

text

```
[REVISAR DUPLICAÇÃO]
"Ambiente local" parece equivalente a "Configuração local".
Sugestão: manter "Configuração local" e incorporar o conteúdo de "Ambiente local" nela.
```

### Instruções para preservar o estilo do mapa

A outra LLM também deveria receber regras sobre consistência:

text

```
Analise o estilo dos tópicos existentes antes de propor conteúdo novo.

Mantenha:
- o mesmo idioma;
- o mesmo padrão de capitalização;
- o mesmo nível de concisão;
- a mesma terminologia;
- a mesma profundidade hierárquica;
- o mesmo tipo de classificação.

Se os tópicos existentes forem nominais, use títulos nominais.
Se forem verbos de ação, mantenha verbos de ação.
Não misture títulos como "Docker", "Configurar Python" e "Boas práticas de segurança" no mesmo nível sem uma razão estrutural.
```

Por exemplo, estes tópicos não seguem o mesmo padrão:

text

```
- Docker
- Configurar Python
- Segurança
- Como instalar dependências
```

Uma versão mais consistente seria:

text

```
- Ferramentas
- Configuração
- Segurança
- Dependências
```

Ou, se o mapa for orientado a ações:

text

```
- Instalar ferramentas
- Configurar ambiente
- Aplicar práticas de segurança
- Gerenciar dependências
```

### Instruções para fatos e sugestões

É importante separar o que a LLM sabe do que está recomendando:

text

```
Classifique cada item como:
- FATO: informação fornecida ou comprovada;
- SUGESTÃO: organização recomendada;
- DECISÃO: escolha que precisa ser confirmada;
- REVISAR: informação insuficiente ou potencialmente incorreta.

Não apresente sugestões como se fossem fatos.
Não inclua versões, números, nomes de ferramentas ou padrões técnicos sem fonte ou sem indicação de que são sugestões.
```

Exemplo:

text

```
[FATO] O projeto utiliza Python.
[SUGESTÃO] Criar um ramo chamado "Gerenciamento de dependências".
[DECISÃO] Escolher entre Poetry e uv.
[REVISAR] Confirmar a versão do Python utilizada no projeto.
```

### Instruções para tópicos técnicos

Para documentação técnica, eu pediria que cada tópico pudesse responder a uma destas perguntas:

- O que é?
- Para que serve?
- Como funciona?
- Como configurar?
- Quais dependências possui?
- Quais decisões precisam ser tomadas?
- Quais problemas podem ocorrer?
- Como validar que está funcionando?
- Qual exemplo concreto representa o conceito?

Modelo:

text

```
[EXPAND]
TÓPICO: Banco de dados

Banco de dados
├── Finalidade
│   └── Armazenar dados persistentes da aplicação
├── Tecnologia
│   └── [REVISAR: informar banco utilizado]
├── Configuração
│   ├── Credenciais
│   ├── URL de conexão
│   └── Migrações
├── Operação
│   ├── Backup
│   ├── Monitoramento
│   └── Controle de acesso
└── Riscos
    ├── Perda de dados
    ├── Exposição de credenciais
    └── Incompatibilidade de schema
```

### Instruções para reorganizações maiores

Quando a LLM identificar problemas estruturais, ela não deve simplesmente reescrever tudo. Deve explicar a transformação:

text

```
[RESTRUCTURE]
ÁREA: Ambiente de Desenvolvimento

PROBLEMA:
As ferramentas, configurações e práticas estão misturadas no mesmo nível.

ESTRUTURA ATUAL:
- Python
- Docker
- Variáveis de ambiente
- Git
- Formatação de código

ESTRUTURA PROPOSTA:
- Ferramentas
  - Python
  - Docker
  - Git
- Configuração
  - Variáveis de ambiente
- Padronização
  - Formatação de código

IMPACTO:
- Preservar todos os tópicos existentes.
- Apenas mover os tópicos para categorias mais claras.
- Não excluir conteúdo.
```

Isso evita que uma reorganização acabe apagando informações importantes.

### Instruções para ordem dos tópicos

Se a ordem visual for relevante:

text

```
Informe a ordem final dos irmãos sempre que:
- os itens representarem etapas;
- houver prioridade;
- houver dependência;
- a sequência tiver significado didático.

Use:
ORDEM: 1. Preparação, 2. Instalação, 3. Configuração, 4. Validação
```

Para uma sequência de processo:

text

```
[ADD]
PAI: Configuração do ambiente
ORDEM:
1. Instalar ferramentas
2. Clonar repositório
3. Configurar variáveis
4. Instalar dependências
5. Executar testes
```

### Instruções para evitar excesso de conteúdo

Eu também limitaria a quantidade de informação por nível:

text

```
- Criar no máximo 5 a 7 ramos principais por tópico.
- Criar no máximo 3 a 6 subtópicos por ramo, salvo quando a lista exigir mais itens.
- Não transformar o mapa em um texto corrido.
- Dividir tópicos muito longos em níveis menores.
- Usar notas ou exemplos apenas quando o detalhe não couber adequadamente em um título.
- Não repetir a mesma explicação em vários ramos.
```

### Instrução final de validação

Antes de entregar as alterações, a outra LLM deveria executar esta checagem:

text

```
VALIDAÇÃO FINAL
- Cada alteração possui uma ação explícita?
- Cada tópico possui caminho completo?
- Os títulos são únicos ou estão desambiguados?
- Algum tópico existente será apagado sem autorização?
- Algum conteúdo foi duplicado?
- A nova hierarquia preserva níveis intermediários?
- Os tópicos-pai possuem filhos claramente relacionados?
- As folhas contêm informação concreta?
- Fatos e sugestões estão separados?
- Há dados incertos marcados como [REVISAR]?
- Todos os tópicos [REVISAR] estão sinalizados para receber cor de fundo vermelha no XMind?
- A ordem foi informada quando necessário?
- A proposta pode ser aplicada sem interpretar intenções ocultas?
```