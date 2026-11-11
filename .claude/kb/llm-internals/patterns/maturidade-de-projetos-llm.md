# Maturidade de Projetos com LLM

> **Purpose**: Onde um projeto com LLM está na escada de evolução (5 níveis), e como escolher
> entre API fechada, open weight e multimodal nativo -- framework para situar o próprio projeto
> e decidir o próximo passo, não um checklist de implementação.
> **MCP Validated**: N/A -- aula de curso, não documentação de uma tecnologia externa.

## When to Use

- Ao avaliar em que estágio um projeto de LLM está e o que falta para o próximo nível
- Ao decidir entre API fechada, modelo open weight ou multimodal nativo para um novo projeto
- Ao explicar para um stakeholder por que "só prompt" não é suficiente para um caso Enterprise

## Implementation

### Os 5 Níveis de Maturidade

```markdown
1. BÁSICO -- prompt com resposta, sem memória, sem ferramentas.

2. PROMPT ENGINEERING -- few-shots, system prompts, templates reutilizáveis.

3. RAG -- base de conhecimento, vetores, retrieval, chunks, embeddings. Grounding entra aqui
   (ver alucinacao-grounding-e-faithfulness.md).

4. AGENTES -- ferramentas (tools/function calling), autonomia: o modelo decide e age, não só
   responde.

5. SISTEMAS AUTÔNOMOS -- multiagentes com autocorreção, long-running statements, cadeia de
   agentes que pensam e tomam decisões. Fronteira de 2026.
```

Cada nível não substitui o anterior -- acumula. Um sistema de nível 5 ainda depende de prompt
engineering (nível 2) e RAG (nível 3) bem feitos por baixo dos panos.

### Tipos de Modelo: Fechado vs. Open Weight vs. Multimodal Nativo

| | API Fechada (OpenAI, Anthropic, Google) | Open Weight (Llama, Mistral) | Multimodal Nativo (ex: Gemini) |
|---|---|---|---|
| Qualidade | Líder de mercado | Se aproxima do fechado (2024-2025) | Alta, mas aumenta a complexidade de uso |
| Custo | Por uso (API) | Infraestrutura própria (fixo) | Varia |
| Controle | Lock-in com o provedor | Total -- pode baixar e fazer fine-tuning | Depende do provedor |
| Privacidade | Dados passam pelo provedor | Total -- roda on-premise | Depende |
| Quando escolher | SaaS, agentes em escala, multimodal premium sem time de infra | Dados sensíveis, customização via fine-tuning, evitar lock-in | Input nativamente multimodal (vídeo+texto+codebase grande, multistep) |
| Trade-off | Sem fine-tuning completo | Exige toda a operação/infra de IA | Complexidade de integração maior |

**Não há escolha universal** -- os três tipos coexistem e servem casos de uso diferentes.

## Por que Importa

Evita duas armadilhas simétricas: tentar resolver um caso de uso Enterprise (nível 4-5) só com
prompt engineering (nível 2, sem grounding nem faithfulness); ou adicionar complexidade de
agentes/multiagentes a um problema que um RAG simples (nível 3) já resolveria.

## Common Mistakes

### Wrong

Pular direto para "agentes" (nível 4) sem ter RAG/grounding (nível 3) bem resolvido; escolher
open weight só por "controle total" sem considerar o custo real de operar a infraestrutura;
escolher API fechada para um caso com dados sensíveis que exigem privacidade total.

### Correct

Avaliar em qual nível o projeto realmente está (não onde a ambição está); subir um nível por vez,
validando a camada anterior; escolher o tipo de modelo pelo critério real (privacidade, custo,
escala, modalidade de input), não pela moda.

## See Also

- [Alucinação, Grounding e Faithfulness](../concepts/alucinacao-grounding-e-faithfulness.md) --
  o que separa o nível 3 (RAG/grounding) do nível 4-5 (Enterprise/faithfulness)
- [Reasoning Models e Chain of Thought](../concepts/reasoning-models-e-chain-of-thought.md) --
  ferramenta usada nos níveis 4-5 para tarefas de planejamento/decisão
- KB `mindset`: [AI Native Engineer](../../mindset/concepts/ai-native-engineer.md) -- o
  profissional que entende esses trade-offs em vez de "usar LLM no automático"
- KB `genai`: [Multi-Agent Systems](../../genai/concepts/multi-agent-systems.md) -- arquitetura
  de produção para o nível 5
