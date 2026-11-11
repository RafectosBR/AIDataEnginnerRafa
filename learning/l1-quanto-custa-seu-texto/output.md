# l1-quanto-custa-seu-texto — Output

> Registro de proveniência para `learning/l1-quanto-custa-seu-texto/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A3  Quanto Custa o Seu Texto.json`
- **Título inferido:** "Tokenomics na Prática: Tokenização, Custos e Otimização de Prompts para
  LLMs"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI" (GNI Fundamentals), aula A3.
  Terceira aula do módulo processada (A0 -> `learning/l1-engrenagem-invisivel/`, A2 ->
  `learning/l1-moeda-secreta-tokens/`).
- **`dominio_principal` (do JSON):** "Engenharia de Conhecimento / LLMs / Tokenização /
  Otimização de Custos"
- **Nível:** intermediário
- **Slides:** não fornecidos/verificados (arquivo `.json` lido diretamente).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/` -- mesma decisão das
aulas A0/A2.

**Cross-referência feita antes de escrever** (protocolo do charter): esta aula reusa vários
exemplos já documentados pela A2 -- "São Paulo"=3/"New York"=2 tokens, a recomendação de system
prompt em inglês, e "RAG reduz tokens evitando enviar documentos inteiros". **Nenhum desses foi
duplicado** -- só o conteúdo genuinamente novo foi adicionado:

1. Exemplo "Engenharia de Dados"=6 tokens vs "Data Engineering"=2 tokens -- mais vívido que o
   exemplo de cidades para termos técnicos, mesmo multiplicador (~3x).
2. Tokenizer evolui por **versão do modelo**, não só por idioma -- mesmo termo
   ("tokenização") custa menos tokens num modelo mais novo (GPT-4WOW) treinado com mais
   português no corpus.
3. JSON/SQL como formatos densos (~0,3 token/caractere) mas recomendados pelo determinismo --
   ângulo de CUSTO que não existia ainda no domínio (KB `prompt-engineering` já cobria o ângulo
   de CONFIABILIDADE/enforcement do mesmo tema, sem duplicação).
4. O playbook operacional completo que a A0 só prometia como "L3 -- custo na prática": a
   ferramenta de medição empírica (tokenizer.vcweb), a fórmula de custo em escala, o exemplo
   numérico enterprise completo (10k docs/dia -> US$1.893/ano), e o checklist de otimização em 3
   camadas.

## O que foi Gerado

**Estendido:**
```
.claude/kb/llm-internals/concepts/tokenizacao-e-economia-de-tokens.md
  # confidence mantida 0.95 (A0+A2+A3). 3 adições: exemplo Engenharia de Dados/Data Engineering
  # na tabela PT/EN; nota sobre tokenizer evoluir por versão de modelo; seção nova "Formatos
  # Densos: JSON e SQL" com ponteiro cruzado para prompt-engineering (output-formatting.md,
  # structured-extraction.md) em vez de duplicar a técnica de enforcement.
```

**Novo:**
```
.claude/kb/llm-internals/patterns/tokenomics-calculo-de-custo.md
  # O playbook que resolve o item L3 do roteiro ("custo na prática"): medição empírica
  # (tiktoken/tokenizer.vcweb), fórmula de custo em escala com o exemplo completo da aula,
  # erro comum (só input), e checklist de otimização em 3 camadas (system prompt EN +
  # tokenizer eficiente + RAG/base vetorial).
```

**Também atualizados** (propagação, sem arquivos novos): `index.md`, `quick-reference.md`
(fórmula de custo, tabela de densidade por formato, novos pitfalls), `patterns/estrutura-modulo-gni-fundamentals.md`
e `concepts/engrenagem-invisivel-8-estagios.md` (L3 do roteiro agora aponta também para o
pattern novo), `.claude/kb/_index.yaml` (pattern registrado, source desta aula, changelog,
`last_updated`), `mapa-mental/data/llm-internals.json` (10 nós novos: 3 estendendo o branch de
tokens existente, 7 em branch novo "Tokenomics na Prática: Ferramenta e Cálculo de Custo").

## Suposições / [REVISAR]

- **"CLKBase"** -- nome do tokenizer citado na transcrição da aula (provavelmente erro de
  transcrição de áudio). Interpretei como referência a `cl100k_base`, o encoding real usado pelo
  `tiktoken` da OpenAI, por ser foneticamente próximo e contextualmente coerente (ferramenta de
  visualização de tokenização). Documentado como suposição no concept, não afirmado como fato
  verificado da ferramenta `tokenizer.vcweb` (que também não verifiquei existir com esse nome
  exato -- pode ser referência a `tiktokenizer.vercel.app` ou similar, com erro de transcrição no
  nome do domínio).
- **"GPT-4WOW"** -- nome de modelo citado na aula, sem correspondência clara com nomenclatura
  oficial da OpenAI. Mantido como citado na fonte (entre aspas/como nome próprio), sem tentar
  mapear para um modelo real específico -- é o padrão já seguido para termos da aula sem
  confirmação externa (mesmo critério do domínio `mindset`).
- **Multiplicador "5,5" da fórmula de custo anual**: a aula usa esse fator sem explicar a
  derivação completa (não é exatamente 365/30=12,17, nem um múltiplo óbvio). Documentado como
  "aproximação do instrutor" no pattern novo, sem inventar uma justificativa que a aula não dá.
- Gaps abertos desde a A0 (atenção, embeddings, reasoning, alucinação, tooling, fine-tuning,
  história L1, PR1/PR4) continuam abertos como estavam -- esta aula aprofunda L3, não abre nem
  resolve nenhum gap novo da lista.
- Nenhum arquivo do ShopAgent foi tocado.
