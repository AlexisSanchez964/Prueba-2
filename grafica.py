import flet as ft


def main(page: ft.Page):
    page.title = "Compilador y generador de código TACxd"
    page.padding = 10
    page.theme_mode = ft.ThemeMode.LIGHT

    # --- PANEL IZQUIERDO: Editor de Código y Botones ---
    txt_editor = ft.TextField(
        multiline=True,
        expand=True,
        hint_text="// Escribe o carga tu código aquí...",
        text_style=ft.TextStyle(font_family="Consolas"),
    )

    btn_cargar = ft.Button(content=ft.Text("Cargar"))
    btn_compilar = ft.Button(content=ft.Text("Comp."))
    btn_exportar = ft.Button(content=ft.Text("Exp."))

    left_panel = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Editor", weight=ft.FontWeight.BOLD, size=18),
                txt_editor,
                ft.Row(
                    controls=[btn_cargar, btn_compilar, btn_exportar],
                    alignment=ft.MainAxisAlignment.START,
                    spacing=10,
                ),
            ],
            expand=True,
        ),
        expand=True,
        padding=10,
    )

    # --- PANEL DERECHO: Pestañas (Flujo Léxico, AST, TAC) ---
    tabla_lexico = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("Tipo", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(label=ft.Text("Lex", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(label=ft.Text("Lin", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(label=ft.Text("Col.", weight=ft.FontWeight.BOLD)),
        ],
        rows=[
            ft.DataRow(cells=[ft.DataCell(ft.Text("PR")), ft.DataCell(ft.Text("if")), ft.DataCell(ft.Text("1")), ft.DataCell(ft.Text("1"))]),
            ft.DataRow(cells=[ft.DataCell(ft.Text("ID")), ft.DataCell(ft.Text("x")), ft.DataCell(ft.Text("1")), ft.DataCell(ft.Text("4"))]),
            ft.DataRow(cells=[ft.DataCell(ft.Text("OP")), ft.DataCell(ft.Text(">")), ft.DataCell(ft.Text("1")), ft.DataCell(ft.Text("6"))]),
            ft.DataRow(cells=[ft.DataCell(ft.Text("NUM")), ft.DataCell(ft.Text("10")), ft.DataCell(ft.Text("1")), ft.DataCell(ft.Text("8"))]),
        ],
    )

    vista_lexico = ft.Container(
        content=ft.Column([tabla_lexico], scroll=ft.ScrollMode.AUTO),
        padding=10,
        expand=True,
    )

    vista_ast = ft.Container(
        content=ft.Text("Vista del Árbol Sintáctico (AST)"),
        alignment=ft.Alignment(0, 0),
        expand=True,
    )

    vista_tac = ft.Container(
        content=ft.Text("Vista de Código Intermedio (TAC)"),
        alignment=ft.Alignment(0, 0),
        expand=True,
    )

    contenedor_vista = ft.Container(
        content=vista_lexico,
        expand=True,
    )

    def cambiar_pestana(nombre: str):
        if nombre == "lexico":
            contenedor_vista.content = vista_lexico
        elif nombre == "ast":
            contenedor_vista.content = vista_ast
        elif nombre == "tac":
            contenedor_vista.content = vista_tac
        page.update()

    barra_pestanas = ft.Row(
        controls=[
            ft.Button(content=ft.Text("Flujo léxico"), on_click=lambda e: cambiar_pestana("lexico")),
            ft.Button(content=ft.Text("AST"), on_click=lambda e: cambiar_pestana("ast")),
            ft.Button(content=ft.Text("TAC"), on_click=lambda e: cambiar_pestana("tac")),
        ],
        spacing=8,
    )

    right_panel = ft.Container(
        content=ft.Column(
            controls=[
                barra_pestanas,
                ft.Divider(height=1),
                contenedor_vista,
            ],
            expand=True,
            spacing=8,
        ),
        expand=True,
        padding=10,
        
        border_radius=5,
    )

    # --- LAYOUT PRINCIPAL ---
    layout = ft.Row(
        controls=[left_panel, right_panel],
        expand=True,
        spacing=15,
    )

    page.add(layout)


if __name__ == "__main__":
    ft.run(main)