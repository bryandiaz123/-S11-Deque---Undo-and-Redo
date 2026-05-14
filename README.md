# Editor Undo/Redo — Sistema con Deque propio

Aplicación Python que simula un sistema de edición con historial de acciones,
undo y redo, usando una clase `Deque` implementada manualmente.

## Estructura del proyecto

```
editor_undo_redo/
├── main.py                  # Punto de entrada
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── deque.py             # Clase Deque propia (estructura principal)
│   ├── editor_history.py    # Lógica del sistema (EditorHistory, Action)
│   └── ui.py                # Interfaz gráfica con Tkinter
└── tests/
    ├── __init__.py
    └── test_sistema.py      # Pruebas unitarias con pytest
```

## Requisitos

- Python 3.12+
- `tkinter` (incluido con Python en Windows/macOS; en Linux: `sudo apt install python3-tk`)
- `pytest` para las pruebas

## Instalación

```bash
pip install pytest
```

## Ejecución

```bash
# Lanzar la interfaz gráfica
python main.py

# Ejecutar pruebas
pytest tests/ -v
```

## Decisiones de diseño

### Clase `Deque`
- Implementada sobre una `list` interna, con toda la lógica encapsulada.
- Proporciona `add_front`, `add_rear`, `remove_front`, `remove_rear`, `peek_front`, `peek_rear`, `is_empty`, `size`, `clear`, `to_list`.
- El extremo **rear** actúa como tope de pila para undo/redo (operación O(1) amortizada).

### Clase `EditorHistory`
- Usa **dos instancias de `Deque`**: `_undo_stack` y `_redo_stack`.
- `add_action` vacía la pila redo (comportamiento estándar de editores).
- Incluye límite `MAX_HISTORY = 100` para evitar crecimiento ilimitado.
- Valida: descripción vacía, contenido idéntico, estados inconsistentes.

### Separación de responsabilidades
- `Deque` → estructura de datos pura, sin conocimiento del dominio.
- `EditorHistory` → lógica de negocio, sin conocimiento de la UI.
- `ui.py` → solo consume `EditorHistory` y renderiza el estado.

## Funcionalidades

| Operación         | Descripción                                      |
|-------------------|--------------------------------------------------|
| Agregar acción    | Registra un cambio con descripción y nuevo texto |
| Undo              | Deshace la última acción                         |
| Redo              | Rehace la última acción deshecha                 |
| Mostrar historial | Pilas undo/redo visibles en tiempo real          |
| Estado actual     | Área de texto con el contenido vigente           |
| Limpiar todo      | Reinicia el sistema completo                     |
