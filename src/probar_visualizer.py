from ast_nodes import ProgramNode, LiteralNode, PrintNode
from ast_visualizer import generar_ast

# Crear un AST mínimo
arbol = ProgramNode([
    PrintNode(LiteralNode(10))
])

# Generar el PNG
ruta = generar_ast(arbol, "prueba_ast")

print("Ruta de la imagen:", ruta)