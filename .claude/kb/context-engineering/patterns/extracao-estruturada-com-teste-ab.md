# Extração Estruturada com Teste A/B

> **Purpose**: Template de prompt Contexto/Instrução/Output para extrair campos de texto
> ruidoso, e o protocolo para provar o ganho comparando com o pedido vago.
> **Confidence**: 0.90 -- aula A2 "O Playground da Instrução Estruturada" (demo ao vivo).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## When to Use

- Extrair entidades/campos de texto não estruturado (relatórios, e-mails, reviews, tickets)
- Convencer alguém (ou a si mesmo) de que estruturar o prompt vale a pena -- com números

## O Caso da Aula

Entrada: *"o cliente José Carlos Almeida fechou ontem, e ele é de 14 de março de 1977, o e-mail
dele é ..., o contrato é de 47 mil anuais, foi uma semana intensa"*.

| | A: pedido vago | B: Contexto/Instrução/Output |
|---|---|---|
| Prompt | "Olha esse texto aí, extrai os dados importantes" | Template abaixo |
| Formato | Texto/tabela + observações não pedidas | JSON com as chaves pedidas |
| Output tokens | 328 | ~101-103 |
| Tempo | baseline | ~3x mais rápido |
| Thinking | Longo | Muito menor |

> "Trabalhar a estrutura do prompt é extremamente crítica."

## Template

```xml
<contexto>
Texto extraído de um relatório de clientes. Pode conter ruído conversacional
(ex: "foi uma semana intensa") que não é dado.
</contexto>

<instrucao>
Extraia: nome, data de nascimento, e-mail, valor do contrato.
Se um campo não existir no texto, retorne null -- não invente nem omita a chave.
</instrucao>

<output>
Somente JSON: {"name": ..., "dob": ..., "email": ..., "contract_value": ...}
</output>
```

Três regras que fazem a diferença:

| Regra | Bloco | Evita |
|---|---|---|
| Avisar sobre ruído conversacional | contexto | Tratar conversa solta como dado |
| `null` para campo ausente | instrução | Alucinação e chaves faltando |
| Chaves exatas do JSON | output | Formato livre, observações extras, tokens a mais |

Em produção, o "Output" vira schema forçado, não texto no prompt -- ver
[Output Forçado como Contrato](../concepts/output-forcado-como-contrato.md).

## Protocolo A/B

```text
1. Rodar o pedido vago → anotar formato, output tokens, tempo, tamanho do Thinking
2. Reescrever com contexto (origem + ruído), instrução (campos + regra null), output (JSON)
3. Rodar de novo no mesmo modelo/Effort → comparar as mesmas 4 métricas
4. Ler os dois Thinkings: onde o modelo hesitou no vago?
```

> "Faça o mesmo prompt, abra um outro prompt, e faça essa estrutura [...] e veja os
> resultados por você mesmo."

## Validação no ShopAgent

Mesmo problema de `src/day1/structured_outputs.py` (Pydantic): extração de campos de texto
livre. Candidato natural: extrair `rating`/`sentiment`/tema de um `comment` de
`gen/data/reviews/reviews.jsonl` nas versões A e B.

## Related

- [Estrutura XML e Anti-Patterns de Instrução](../concepts/estrutura-xml-e-anti-patterns-de-instrucao.md) -- a teoria (A1)
- [Playground e Controles de Raciocínio](../concepts/playground-e-controles-de-raciocinio.md) -- onde a demo roda
- KB `pydantic`: [LLM Output Validation](../../pydantic/patterns/llm-output-validation.md) -- validação em código
