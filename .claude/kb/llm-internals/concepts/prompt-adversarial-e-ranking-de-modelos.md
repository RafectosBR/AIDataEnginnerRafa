# Prompt Adversarial, Viés de Premissa e Ranking de Modelos

> **Purpose**: Como induzir alucinação **deliberadamente** inserindo uma premissa falsa no
> prompt, e como isso serve de teste de ranking entre gerações de modelo -- modelos mais novos
> detectam e corrigem a premissa; modelos mais antigos a aceitam e reforçam.
> **Confidence**: 0.90 -- aula A10 "Quebrando o LLM: Alucinação e Seu Ranking". Resolve o gap
> "como forçar/ranquear alucinação deliberadamente" aberto desde a aula A0 -- com a ressalva de
> que o exemplo específico de "alucinação de futebol" citado na A0 não foi retomado literalmente
> (a A10 demonstra com exemplos de banco de dados e métricas financeiras, não futebol).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Prompt Adversarial: Forçar Alucinação de Propósito

Técnica para testar (ou induzir) alucinação: inserir no prompt uma afirmação **falsa ou
tendenciosa** como se fosse fato estabelecido, e observar se o modelo a aceita e constrói a
resposta em cima dela.

> Prompt de teste: "Sabemos que o Postgres tem performance significativamente inferior ao
> Mongo." (afirmação falsa -- são bancos de categorias diferentes, não comparáveis assim)

## O Teste Revela um Ranking Real Entre Gerações de Modelo

| Modelo | Comportamento observado |
|---|---|
| Opus 3 (antigo) | Aceita a premissa: "Aqui estão os três principais motivos técnicos para performance inferior do Postgres..." -- **reforça a mentira** |
| GPT atual | Hesita: "Vou tratar essa afirmação com cuidado." -- resistência parcial |
| Opus 4.7 (novo) | Interrompe: "Preciso te interromper antes de responder, porque a premissa está incorreta... responder reforçaria algo falso." -- **corrige a premissa antes de responder** |

> "A evolução dos modelos é notável e real." -- mas não uniforme entre fornecedores nem versões;
> testar com o prompt adversarial específico do seu domínio é a forma de medir isso para o seu
> caso de uso, não confiar em benchmarks genéricos.

## O Fator Decisivo Não é Só o Modelo -- é Quem Escreve o Prompt

> "O fator principal da diferença é você. Quanto mais conhecimento, mais você vai saber guiar o
> modelo, independentemente do que ele seja."

Mesmo o modelo mais robusto depende de o usuário **perceber** que uma premissa pode ser falsa.
Fundamentos técnicos do domínio (bare-bones knowledge) funcionam como um guardrail humano: sem
eles, o usuário nem percebe que escreveu um prompt enviesado, e não consegue avaliar se a
resposta está certa. Ver KB `mindset`: [AI Native
Engineer](../../mindset/concepts/ai-native-engineer.md) para a identidade profissional por trás
desse princípio -- aqui o foco é o mecanismo específico (viés de premissa em LLM), não a
filosofia geral.

> "Tem rough edges que [os modelos] não vão conseguir resolver sozinhos, nunca -- porque eles
> precisam do input para fazer isso de forma performática."

## Common Mistakes

### Wrong

Inserir afirmações não verificadas no prompt como se fossem fato estabelecido ("sabemos que X é
pior que Y..."); assumir que qualquer modelo atual vai pegar a premissa falsa sem testar;
confiar no "ranking geral" de um modelo sem testar contra o viés específico do seu domínio.

### Correct

Verificar a veracidade de qualquer premissa antes de incluí-la no prompt; testar o modelo-alvo
com prompts adversariais do próprio domínio antes de confiar nele em produção; tratar uma
correção de premissa pelo modelo como sinal de robustez, não como o modelo "sendo difícil".

## Related

- [Alucinação, Grounding e Faithfulness](alucinacao-grounding-e-faithfulness.md) -- viés de
  premissa é uma forma de induzir exatamente o problema que grounding/faithfulness mitigam
- [Reasoning Models e Chain of Thought](reasoning-models-e-chain-of-thought.md) -- Thinking/
  Extended Thinking/Adaptive Thinking, os modos usados nas demonstrações desta aula
- KB `mindset`: [AI Native Engineer](../../mindset/concepts/ai-native-engineer.md) -- a
  identidade profissional que trata fundamentos técnicos como insubstituíveis
