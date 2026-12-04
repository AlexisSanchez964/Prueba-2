from graphviz import Digraph

def obtener_etiqueta(nodo):
    """Obtiene el nombre y la información de cada nodo AST."""

    nombre = type(nodo).__name__

    if nombre == "ProgramNode":
        return "PROGRAM"

    elif nombre == "DeclNode":
        return f"DECLARATION\n{nodo.type_name} {nodo.var_name}"

    elif nombre == "AssignNode":
        return f"ASSIGN\n{nodo.var_name}"

    elif nombre == "BinOpNode":
        return f"BINOP\n{nodo.op}"

    elif nombre == "UnaryOpNode":
        return f"UNARYOP\n{nodo.op}"

    elif nombre == "LiteralNode":
        return f"LITERAL\n{nodo.value}"

    elif nombre == "VarNode":
        return f"VARIABLE\n{nodo.var_name}"

    elif nombre == "IfNode":
        return "IF"

    elif nombre == "WhileNode":
        return "WHILE"

    elif nombre == "ReadNode":
        return f"READ\n{nodo.var_name}"

    elif nombre == "PrintNode":
        return "PRINT"

    elif nombre == "ErrorNode":
        return "ERROR"

    return nombre


def generar_ast(raiz, nombre_archivo="ast"):
    """Genera una imagen PNG a partir del AST."""

    if raiz is None:
        raise ValueError("No existe un AST para visualizar.")

    grafo = Digraph("AST", format="png")

    grafo.attr(rankdir="TB", bgcolor="white")
    grafo.attr(
        "node",
        shape="box",
        style="rounded,filled",
        fillcolor="#DBEAFE",
        color="#2563EB",
        fontname="Consolas"
    )

    contador = 0

    def recorrer(nodo, padre=None, relacion=""):

        nonlocal contador

        identificador = f"n{contador}"
        contador += 1

        grafo.node(
            identificador,
            label=obtener_etiqueta(nodo)
        )

        if padre is not None:
            grafo.edge(
                padre,
                identificador,
                label=relacion
            )

        for nombre, hijo in nodo.children():
            recorrer(hijo, identificador, nombre)

    recorrer(raiz)

    ruta = grafo.render(
        filename=nombre_archivo,
        cleanup=True
    )

    return ruta
