# Depurar Embeddings com o TensorFlow Embedding Projector

> **Purpose**: Playbook para inspecionar visualmente a geometria de um espaço de embeddings
> (`project.tensorflow.org`) e usar isso para depurar um RAG que recupera resultados estranhos,
> em vez de só suspeitar do modelo generativo.
> **MCP Validated**: N/A -- aula de curso, não documentação de uma tecnologia externa.

## When to Use

- Um RAG retorna chunks irrelevantes ou alucina, e não está claro se o problema é geração,
  retrieval ou os embeddings em si
- Antes de confiar em "relações semânticas" de um modelo de embedding para um domínio
  específico (jurídico, médico, financeiro) sem validar empiricamente
- Para ensinar/explicar de forma tangível o que `embeddings-fundamentos.md` descreve em
  matemática -- ver a geometria em vez de só ler sobre ela

## Implementation

### 1. Explorar o espaço vetorial

Acesse `project.tensorflow.org` (TensorFlow Embedding Projector): digite uma palavra, veja seus
**Neighbors** (vizinhos por similaridade de cosseno/distância) e o peso de cada relação. Clique
num vizinho para expandir a investigação.

```markdown
Exemplo da aula: buscar "King" -> vizinhos (Kingdom, Making, Working...) -> clicar de novo ->
Neighbors por relevância (Battle, England, Kings, Wife, Father, Successor) -> clicar em
"Successor" -> ver peso da relação predecessor/sucessor.
```

### 2. Esperar a formação de famílias semânticas

Dar zoom out e aguardar: palavras se agrupam visualmente em clusters por tema (cidades, países,
termos de parentesco, nomes) -- sem que ninguém tenha rotulado essas categorias manualmente. É a
prova visual de que o modelo "organizou o conhecimento" por conta própria durante o treinamento.

### 3. Checar se a geometria é a que o SEU domínio espera

**A organização espacial não é universal -- é 100% um reflexo do corpus de treino.** Antes de
confiar num modelo de embedding para o seu RAG, digite termos do seu próprio domínio e veja se
os vizinhos fazem sentido.

```markdown
Exemplo da aula: "Python" -> script, Perl, Java (viés de corpus técnico/programação)
            "database" -> Web, directory, file (viés de corpus de informática)
```

Se os vizinhos de um termo do seu domínio não fazem sentido, o problema pode estar no **modelo
de embedding escolhido** (treinado num corpus diferente do seu), não na sua lógica de RAG.

### 4. Usar a visualização como ferramenta de debug do pipeline, não só didática

> "Quando você cria um sistema de RAG, o que você consegue fazer é debogar cada pedacinho desse
> aqui que você tá vendo."

O pipeline de RAG é: texto → chunks → embed → Vector Database → query embed → similaridade →
retrieve (detalhado em
[Embeddings, Similaridade e RAG](../concepts/embeddings-similaridade-e-rag.md)). A visualização
3D é a mesma geometria "por dentro" desse Vector Database -- útil para checar, etapa por etapa,
se o chunking fragmentou mal o significado, se o embedding colocou chunks relacionados longe
uns dos outros, ou se o modelo escolhido simplesmente não entende o vocabulário do seu domínio.

## Por que Importa

Um RAG que "não entende sinônimo" ou "recupera lixo" é quase sempre tratado como problema do
LLM generativo. Na prática, a causa mais comum está uma etapa antes: embeddings mal escolhidos
para o domínio, ou chunking que quebrou o significado. Inspecionar a geometria visualmente torna
esse diagnóstico concreto em vez de tentativa e erro.

## Common Mistakes

### Wrong

Assumir que as relações semânticas de um modelo de embedding são universais e vão funcionar
igual para qualquer domínio, sem validar; culpar o modelo generativo quando o problema está na
recuperação.

### Correct

Validar a geometria do modelo de embedding com termos do próprio domínio antes de adotá-lo para
produção; quando o RAG falha, depurar etapa por etapa (chunking → embedding → armazenamento →
recuperação) em vez de só ajustar o prompt do LLM generativo.

## See Also

- [Embeddings: Fundamentos](../concepts/embeddings-fundamentos.md) -- a matemática por trás da
  geometria explorada aqui
- [Embeddings, Similaridade e RAG](../concepts/embeddings-similaridade-e-rag.md) -- o fluxo
  completo de RAG que esta ferramenta ajuda a depurar
- [Engrenagem Invisível: os 8 Estágios](../concepts/engrenagem-invisivel-8-estagios.md) -- este
  playbook resolve o gap de visualização do estágio 3 (Embeddings)
