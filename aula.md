# Filas (FIFO)

Uma fila (*queue*) e uma estrutura de dados linear em que a insercao de elementos e realizada em uma extremidade (final) e a remocao e realizada na outra extremidade (inicio). Assim como em uma fila de pessoas no mundo real, o primeiro a entrar sera o primeiro a sair, o que caracteriza o principio FIFO (*First In, First Out*).

Alem disso, filas sao estruturas restritivas no sentido de que um elemento nao pode ultrapassar seu antecessor. A ordem de atendimento e estritamente determinada pela sequencia de chegada.

Um exemplo classico do uso de filas e o de um servidor de impressao. Esse servidor precisa lidar com multiplas requisicoes de impressao que chegam ao longo do tempo. Para organizar essas requisicoes, o software da impressora mantem uma fila de impressao, garantindo que os trabalhos sejam processados sequencialmente, de acordo com a ordem de chegada.

---

## Implementacao de um TAD Fila

Para implementar um Tipo Abstrato de Dados (TAD) Fila, devemos definir:

- Suas variaveis internas (estrutura de armazenamento);
- As operacoes permitidas sobre seus elementos.

As operacoes fundamentais sao:

- `enqueue(x)`: insere o elemento `x` no final da fila;
- `dequeue()`: remove e retorna o elemento no inicio da fila;
- `front()`: retorna o elemento no inicio sem remove-lo;
- `is_empty()`: verifica se a fila esta vazia.

Observe que, embora conceitualmente diferente, a implementacao de uma fila possui operacoes semelhantes as de uma pilha, diferenciando-se principalmente na politica de insercao e remocao de elementos.

---

## Representacao visual

Figura 1: Em uma estrutura de dados do tipo Fila, a insercao (`enqueue`) e sempre no final e a remocao (`dequeue`) e sempre no inicio.

> No notebook original, havia imagens anexadas (`attachment:image.png`) para ilustracao da estrutura e da sequencia de operacoes.

---

A tabela (imagem no notebook original) ilustra uma sequencia de operacoes realizadas sobre uma fila `Q`, bem como o conteudo da fila apos cada operacao, o valor retornado (quando aplicavel) e a descricao correspondente.

---

## Estrutura base

Durante a criacao da fila, devemos inicializar a referencia `head` com `None`, indicando que a fila esta vazia, e definir o tamanho como zero.

```python
class Node:
    def __init__(self, data=None):
        self.data = data            # armazena o dado
        self.next = None            # referencia para o proximo no
```

```python
class Queue:
    def __init__(self):
        self.head = None            # indica a posicao para remocao (inicio da fila)
        self.tail = None            # indica a posicao para insercao (final da fila)
        self._size = 0              # armazena o numero atual de elementos na fila
```

---

## Operacao `enqueue()`

A operacao `enqueue()` insere um novo elemento no final do encadeamento, isto e, na cauda da fila.

Observe que, nessa implementacao, a operacao `enqueue()` possui complexidade `O(1)`, pois envolve apenas a atualizacao da referencia `tail`. Essa referencia elimina a necessidade de percorrer toda a lista ate alcancar o ultimo no para inserir o novo elemento.

```python
# Insere um elemento na fila
def enqueue(self, elem):
    node = Node(elem)
    if self.tail is None:           # Fila vazia
        self.tail = node            # Ultimo no da lista aponta para o novo no
        self.head = node            # Primeiro no da lista aponta para o novo no
    else:
        self.tail.next = node       # Ultimo elemento aponta para o novo no
        self.tail = node            # Novo no passa a ser o ultimo elemento da fila
    self._size = self._size + 1
```

---

## Operacao `dequeue()`

A operacao `dequeue()` remove o elemento presente no inicio da fila:

```python
# Remove um elemento do inicio da fila
def dequeue(self):
    if self._size > 0:
        elem = self.head.data
        self.head = self.head.next
        self._size = self._size - 1
        return elem
    raise IndexError("The queue is empty")
```

Da mesma forma que a operacao `enqueue()`, a operacao `dequeue()` tambem possui complexidade `O(1)`, pois envolve apenas a atualizacao da referencia `head`.

---

## Testes

```python
class Node:
    def __init__(self, data=None):
        self.data = data            # armazena o dado
        self.next = None            # referencia para o proximo no


class Queue:
    def __init__(self):
        self.head = None            # indica a posicao para remocao (inicio da fila)
        self.tail = None            # indica a posicao para insercao (final da fila)
        self._size = 0              # armazena o numero atual de elementos na fila

    # Insere um elemento na fila
    def enqueue(self, elem):
        node = Node(elem)
        if self.tail is None:           # Fila vazia
            self.tail = node            # Ultimo no da lista aponta para o novo no
            self.head = node            # Primeiro no da lista aponta para o novo no
        else:
            self.tail.next = node       # Ultimo elemento aponta para o novo no
            self.tail = node            # Novo no passa a ser o ultimo elemento da fila
        self._size = self._size + 1

    # Remove um elemento do inicio da fila
    def dequeue(self):
        if self._size > 0:
            elem = self.head.data
            self.head = self.head.next
            self._size = self._size - 1
            return elem
        raise IndexError("The queue is empty")

    # Retorna o inicio da fila
    def front(self):
        if self._size > 0:
            elem = self.head.data
            return elem
        raise IndexError("The queue is empty")

    # Retorna o tamanho da fila
    def __len__(self):
        return self._size

    # Exibe itens da fila
    def show(self):
        pointer = self.head
        while pointer:
            print(pointer.data)
            pointer = pointer.next
```

```python
fila = Queue()
fila.show()
```

```python
fila.enqueue(5)
fila.show()
```

```python
fila.enqueue(9)
fila.enqueue(True)
fila.enqueue("Estrutura de Dados")
fila.enqueue(42)
fila.show()
```

```python
fila.dequeue()
```

```python
fila.show()
```

```python
fila.front()
```
