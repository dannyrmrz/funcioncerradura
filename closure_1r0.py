def closure(items, grammar):
    """
    Calcula la cerradura de un conjunto de ítems LR(0).
    
    items   : lista de tuplas (lado_izquierdo, produccion, posicion_punto)
              Ejemplo: [("S'", ["S"], 0)]  →  S' → •S
    grammar : diccionario { "NoTerminal": [["símbolo1", ...], ...] }
    """
    result = list(items)
    # Usamos un set para no agregar duplicados
    seen = set((lhs, tuple(prod), pos) for lhs, prod, pos in result)

    i = 0
    while i < len(result):
        lhs, prod, pos = result[i]
        
        # Si el punto no está al final y lo que sigue es un no-terminal
        if pos < len(prod):
            siguiente = prod[pos]
            
            if siguiente in grammar:
                # Agregar todos los ítems B → •γ para cada producción de B
                for produccion in grammar[siguiente]:
                    nuevo = (siguiente, tuple(produccion), 0)
                    if nuevo not in seen:
                        seen.add(nuevo)
                        result.append((siguiente, list(produccion), 0))
                        print(f"  Agregado: {formato(siguiente, list(produccion), 0)}")
        i += 1

    return result


def formato(lhs, prod, pos):
    """Muestra un ítem de forma legible, por ejemplo: S → a•L"""
    lado_derecho = list(prod)
    lado_derecho.insert(pos, "•")
    return f"{lhs} → {''.join(lado_derecho) if lado_derecho else 'ε'}"


def mostrar_conjunto(items):
    for lhs, prod, pos in items:
        print(f"  {formato(lhs, prod, pos)}")


# ─── Gramáticas ────────────────────────────────────────────────

# Gramática de clase
gramatica_clase = {
    "E'": [["E"]],
    "E":  [["E", "+", "T"], ["T"]],
    "T":  [["T", "*", "F"], ["F"]],
    "F":  [["(", "E", ")"], ["id"]],
}

# Gramática 1: S → SS+ | SS* | a
gramatica_1 = {
    "S'": [["S"]],
    "S":  [["S", "S", "+"], ["S", "S", "*"], ["a"]],
}

# Gramática 2: S → (S) | ε
gramatica_2 = {
    "S'": [["S"]],
    "S":  [["(", "S", ")"], []],   # [] representa ε
}

# Gramática 3: S → L  /  L → aL | a
gramatica_3 = {
    "S'": [["S"]],
    "S":  [["L"]],
    "L":  [["a", "L"], ["a"]],
}


def calcular_cerradura(nombre, item_inicial, gramatica):
    print(f"\n{'='*50}")
    print(f"  {nombre}")
    print(f"{'='*50}")
    print(f"Ítem inicial:")
    print(f"  {formato(*item_inicial)}")
    print(f"\nÍtems agregados durante la cerradura:")
    resultado = closure([item_inicial], gramatica)
    print(f"\nCerradura completa:")
    mostrar_conjunto(resultado)


# ─── Pruebas ────────────────────────────────────────────────────

if __name__ == "__main__":

    # Gramática de clase — I0
    calcular_cerradura(
        "Gramática clase — I₀: closure({E' → •E})",
        ("E'", ["E"], 0),
        gramatica_clase
    )

    # Gramática 1 — I0
    calcular_cerradura(
        "Gramática 1 — I₀: closure({S' → •S})",
        ("S'", ["S"], 0),
        gramatica_1
    )

    # Gramática 2 — I0
    calcular_cerradura(
        "Gramática 2 — I₀: closure({S' → •S})",
        ("S'", ["S"], 0),
        gramatica_2
    )

    # Gramática 3 — I0
    calcular_cerradura(
        "Gramática 3 — I₀: closure({S' → •S})",
        ("S'", ["S"], 0),
        gramatica_3
    )

    # Ejemplo con punto en otra posición (G3 — I3)
    calcular_cerradura(
        "Gramática 3 — I₃: closure({L → a•L})",
        ("L", ["a", "L"], 1),
        gramatica_3
    )