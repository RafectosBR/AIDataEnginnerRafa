# Cálculo de Custo de Tokenomics na Prática

> **Purpose**: Playbook operacional para medir tokenização empiricamente e projetar custo de
> tokens em escala, antes de colocar uma aplicação de LLM em produção.
> **MCP Validated**: N/A -- aula de curso, não documentação de uma tecnologia externa.

## When to Use

- Antes de estimar orçamento mensal/anual de uma aplicação LLM que processa volume alto de
  texto (ex: pipeline de documentos, chatbot de atendimento, RAG enterprise)
- Ao escolher entre modelos/tokenizers diferentes para o mesmo caso de uso
- Ao decidir se vale a pena investir em RAG + base vetorial em vez de enviar documentos
  completos ao LLM

## Implementation

### 1. Medir tokenização empiricamente

Use uma ferramenta de visualização de tokens (ex: `tokenizer.vcweb`, ou `tiktoken` via código)
para medir -- não estimar -- quantos tokens um texto real do seu domínio consome no tokenizer do
modelo-alvo. Compare o mesmo texto em português e inglês, e em formatos diferentes (texto livre
vs. JSON/SQL) antes de assumir o custo.

```python
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")  # ou o encoding do modelo-alvo
texto_pt = "Engenharia de Dados"
texto_en = "Data Engineering"
print(len(enc.encode(texto_pt)), len(enc.encode(texto_en)))  # ex: 6 vs 2
```

### 2. Calcular custo em escala

Fórmula: `volume_diario × tokens_por_item × preco_por_milhao_tokens = custo_diario`. Projetar
para mês (`× 30`) e ano (multiplicador do instrutor: `× 5.5`, aproximação de 365/30 com folga
para picos de uso).

```markdown
Exemplo (aula A3):
  10.000 documentos/dia × 500 tokens/documento = 5.000.000 tokens/dia
  5.000.000 tokens/dia × US$ 2,50 / 1.000.000 tokens = US$ 12,50/dia (input)
  US$ 12,50/dia × 30 = US$ 375/mês
  US$ 375/mês × 5,5 = US$ 1.893/ano
```

**Erro comum**: parar aqui. Este cálculo cobre só o **input**. Repita a mesma fórmula para os
tokens de **output** (geralmente com preço por milhão mais alto) e some os dois -- orçamento
calculado só com input estoura na prática.

### 3. Otimizar em camadas

Nenhuma otimização isolada resolve tudo -- elas se somam:

```markdown
1. SYSTEM PROMPT EM INGLÊS -- mesma instrução, menos tokens de input por chamada
   (ver tokenizacao-e-economia-de-tokens.md). Trade-off: validar que a qualidade da resposta
   para o usuário final em português não piora.

2. MODELO/TOKENIZER MAIS EFICIENTE -- medir (passo 1) se um modelo mais recente, com tokenizer
   melhor treinado em português, reduz tokens para o mesmo conteúdo antes de trocar de modelo
   só por esse motivo.

3. RAG + BASE VETORIAL -- não enviar documentos inteiros ao LLM a cada chamada. Gerar
   embeddings, armazenar em base vetorial, recuperar só os trechos relevantes (ver
   ../concepts/janela-de-contexto-e-rag-tokens.md). É a otimização de maior impacto em volume
   alto -- reduz o "tokens por item" da fórmula do passo 2 diretamente.
```

> "Colocar os documentos pra um LLM é diferente de você criar um processo e armazenar isso [...]
> numa base vetorial." -- a diferença é exatamente o termo "tokens_por_item" da fórmula de custo.

## Por que Importa

Decisões de arquitetura (RAG vs. enviar tudo, idioma do system prompt, escolha de modelo) que
parecem só técnicas são, na prática, decisões financeiras. Medir antes de decidir evita
descobrir o custo real só depois que a aplicação já está em produção e em escala.

## Common Mistakes

### Wrong

Estimar custo de tokens "de olho" a partir da contagem de palavras, ignorar o custo de output,
ou enviar documentos inteiros ao LLM a cada chamada "porque é mais simples de implementar".

### Correct

Medir tokens reais com a ferramenta/tokenizer do modelo-alvo, calcular input + output, e aplicar
as 3 camadas de otimização antes de assumir que o custo em escala é aceitável.

## See Also

- [Tokenização e Economia de Tokens](../concepts/tokenizacao-e-economia-de-tokens.md) -- a
  origem do multiplicador de custo por idioma e formato usado na fórmula aqui
- [Janela de Contexto, RAG e Custo de Tokens](../concepts/janela-de-contexto-e-rag-tokens.md) --
  detalha por que RAG reduz "tokens por item" (chunking/recall/re-ranking)
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- arquitetura de
  aplicação para implementar a camada 3 deste playbook
