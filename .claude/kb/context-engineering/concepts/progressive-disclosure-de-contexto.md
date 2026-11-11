# Progressive Disclosure de Contexto

> **Purpose**: O princípio operacional que une os seis blocos da engenharia de contexto --
> não pré-carregar a RAM; trazer só o necessário no momento necessário. Fecha o gap deixado
> pelas aulas A0 e A1.
> **Confidence**: 0.90 -- aula A3 "A Metáfora Definitiva: O LLM como OS".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Não é o Progressive Disclosure de comunicação

KB `communication`: [Progressive Disclosure](../../communication/concepts/progressive-disclosure.md)
é técnica de **escrita para humanos** (headline → summary → detail). Aqui o mesmo nome, migrado
de UX, descreve **o que entra na context window do LLM**. Não misturar os dois arquivos.

## A Regra

> "Não pré-carregue tudo na RAM. Traga só o necessário no momento necessário."

Antes de cada turno, decidir: (1) o que esta conversa/tarefa precisa agora; (2) em que *time
frame* aquilo será útil; (3) buscar no disco só então. O resto fica persistido -- não na janela.

Isso é a mitigação principal de [Context Rot](context-rot.md) (volume) e o complemento de
Lost in the Middle (posição): menos tokens irrelevantes *e* os tokens que entram vão para as
extremidades certas -- ver [Run vs RAG](run-vs-rag-arquitetura-hibrida.md).

## Mecânica (o que a A3 detalha)

```text
1. Receber a demanda → identificar o necessário para ESTE turno
2. Acessar o disco (filtro / leitura) → Top K → re-ranking
3. Comprimir: small chunks + resumo -- não o documento inteiro
4. Colocar o necessário na RAM no momento necessário
5. Ao final do turno: comprimir, resumir, armazenar para recuperação futura
```

XML / JSON Schema / Markdown (aula A1) funcionam bem com esse fluxo: as tags marcam fronteiras
do que já foi revelado, em vez de despejar o disco inteiro numa tag só.

**Estar em memória não garante recuperação eficiente.** Chunks grandes e stuffing produzem
ruído; chunks pequenos melhoram recall e sinal.

O *como* fino de compressão/sumarização de turno e calibração de Top K continuam gaps -- a
aula nomeia as peças, não o cookbook. O contexto fixo de toda sessão (o que sempre sobe para a
RAM) é o [Agents.md](agents-md-fonte-unica-de-contexto.md) (A4) -- carregado **antes** de o
Progressive Disclosure da tarefa começar (A5).

## Common Mistakes

### Wrong

Cliente tem 2M de tokens de janela e manda "coloca tudo na RAM". O agente herda ruído, custo,
latência e Lost in the Middle. Stuffing total é o anti-pattern desta aula.

### Correct

Arquitetura híbrida: context window viva para o turno; RAG/disco para histórico; progressive
disclosure como política de *quando* cada pedaço sobe para a RAM.

## Related

- [LLM como Sistema Operacional](llm-como-sistema-operacional.md) -- RAM vs disco
- [Os 6 Blocos](../patterns/seis-blocos-de-context-engineering.md) -- o processo que este
  princípio une
- [Context Rot](context-rot.md) -- o sintoma que esta regra mitiga
- KB `communication`: [Progressive Disclosure](../../communication/concepts/progressive-disclosure.md) --
  homônimo, outro público (humano, não janela do modelo)
