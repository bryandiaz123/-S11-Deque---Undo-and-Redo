"""
Implementación propia de la estructura de datos Deque (Double-Ended Queue).
No utiliza collections.deque ni ninguna estructura de Python como sustituto.
"""


class Deque:
    """
    Deque (Double-Ended Queue) implementado manualmente usando una lista interna.
    Permite agregar y remover elementos desde ambos extremos en O(1) amortizado.
    """

    def __init__(self):
        self._data: list = []

    # ── inserción ──────────────────────────────────────────────────────────────

    def add_front(self, item) -> None:
        """Agrega un elemento al frente del deque."""
        self._data.insert(0, item)

    def add_rear(self, item) -> None:
        """Agrega un elemento al final del deque."""
        self._data.append(item)

    # ── extracción ─────────────────────────────────────────────────────────────

    def remove_front(self):
        """
        Elimina y retorna el elemento del frente.
        Lanza IndexError si el deque está vacío.
        """
        if self.is_empty():
            raise IndexError("remove_front() en un Deque vacío")
        return self._data.pop(0)

    def remove_rear(self):
        """
        Elimina y retorna el elemento del final.
        Lanza IndexError si el deque está vacío.
        """
        if self.is_empty():
            raise IndexError("remove_rear() en un Deque vacío")
        return self._data.pop()

    # ── consulta ───────────────────────────────────────────────────────────────

    def peek_front(self):
        """Retorna el elemento del frente sin eliminarlo."""
        if self.is_empty():
            raise IndexError("peek_front() en un Deque vacío")
        return self._data[0]

    def peek_rear(self):
        """Retorna el elemento del final sin eliminarlo."""
        if self.is_empty():
            raise IndexError("peek_rear() en un Deque vacío")
        return self._data[-1]

    def is_empty(self) -> bool:
        """Retorna True si el deque no contiene elementos."""
        return len(self._data) == 0

    def size(self) -> int:
        """Retorna la cantidad de elementos en el deque."""
        return len(self._data)

    def to_list(self) -> list:
        """Retorna una copia de los elementos como lista (frente → final)."""
        return list(self._data)

    # ── utilidades ─────────────────────────────────────────────────────────────

    def clear(self) -> None:
        """Vacía el deque."""
        self._data.clear()

    def __len__(self) -> int:
        return self.size()

    def __repr__(self) -> str:
        return f"Deque({self._data})"

    def __iter__(self):
        return iter(list(self._data))
