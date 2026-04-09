# Simulador Round-Robin com filas

class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self, elem):
        node = Node(elem)
        if self.tail is None:
            self.tail = node
            self.head = node
        else:
            self.tail.next = node
            self.tail = node
        self._size = self._size + 1

    def dequeue(self):
        if self._size > 0:
            elem = self.head.data
            self.head = self.head.next
            self._size = self._size - 1
            if self._size == 0:
                self.tail = None
            return elem
        raise IndexError("A fila esta vazia")

    def front(self):
        if self._size > 0:
            return self.head.data
        raise IndexError("A fila esta vazia")

    def __len__(self):
        return self._size

    def show(self):
        pointer = self.head
        while pointer:
            print(pointer.data)
            pointer = pointer.next


def fila_em_linha(Q):
    """Texto da fila: frente (token) a esquerda, fim a direita."""
    partes = []
    p = Q.head
    while p:
        proc = p.data
        partes.append(f"P{proc.pid}({proc.tempo_restante})")
        p = p.next
    return "  [ " + " | ".join(partes) + " ]" if partes else "  [ vazia ]"


class Processo:
    def __init__(self, pid, tempo_restante):
        self.pid = pid
        self.tempo_restante = tempo_restante

    def __str__(self):
        return f"P{self.pid} restam {self.tempo_restante} u.t."


def round_robin(MAX, lista_processos):
    Fila = Queue()
    for p in lista_processos:
        Fila.enqueue(p)

    rodada = 0
    print("Inicio: fila de prontos (esquerda = frente, quem tem o token)")
    print(fila_em_linha(Fila))
    print()

    while len(Fila) > 0:
        rodada += 1
        atual = Fila.dequeue()
        executa = min(MAX, atual.tempo_restante)
        atual.tempo_restante = atual.tempo_restante - executa

        print(f"--- Passo {rodada} ---")
        print(f"  Quem usa a CPU: processo P{atual.pid}")
        print(f"  Tempo deste quantum: {executa} u.t. (limite MAX = {MAX})")
        print(f"  Tempo que P{atual.pid} ainda precisa: {atual.tempo_restante} u.t.")

        if atual.tempo_restante > 0:
            Fila.enqueue(atual)
            print("  O que acontece: ainda nao terminou -> volta para o FIM da fila (enqueue).")
        else:
            print("  O que acontece: terminou -> sai da fila de prontos (nao volta).")

        print("  Fila de prontos depois:")
        print(fila_em_linha(Fila))
        print()

    print(f"Fim: {rodada} passos no total.")


if __name__ == "__main__":
    MAX = 2
    processos = [
        Processo(1, 5),
        Processo(2, 3),
        Processo(3, 1),
    ]
    print("Simulador Round-Robin")
    print("Unidade de tempo (u.t.) = fatia de CPU.")
    print(f"Quantum MAX = {MAX} u.t. por vez.")
    print()
    round_robin(MAX, processos)
    print("Todos os processos terminaram.")
