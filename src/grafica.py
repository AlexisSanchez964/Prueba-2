import asyncio
import tkinter as tk
from tkinter import filedialog
import flet as ft


def main(page: ft.Page):
    page.title = "Generador y compilador de código TAC"
    page.padding = 18
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0F172A"

    FUENTE = "Bradley Hands ITC"
    FALLBACK_FUENTES = ["Consolas"]
    page.theme = ft.Theme(font_family=FUENTE)

    tk_root = tk.Tk()
    tk_root.withdraw()
    tk_root.attributes("-topmost", True)

    def texto_estilizado(
        valor: str,
        size: int = 16,
        color: str = "#F8FAFC",
        weight: ft.FontWeight | None = None,
    ) -> ft.Text:
        return ft.Text(
            valor,
            size=size,
            color=color,
            weight=weight,
            font_family=FUENTE,
            font_family_fallback=FALLBACK_FUENTES,
        )

    estado_archivo = texto_estilizado(
        "Sin archivo .fi cargado",
        size=13,
        color="#94A3B8",
    )

    tabla_lexico = ft.DataTable(
        column_spacing=75,
        horizontal_margin=28,
        data_row_min_height=54,
        data_row_max_height=64,
        heading_row_height=60,
        heading_row_color="#1D4ED8",
        data_row_color="#1E293B",
        columns=[
            ft.DataColumn(label=texto_estilizado("Tipo", weight=ft.FontWeight.BOLD, size=18, color="#FFFFFF")),
            ft.DataColumn(label=texto_estilizado("Lex", weight=ft.FontWeight.BOLD, size=18, color="#FFFFFF")),
            ft.DataColumn(label=texto_estilizado("Lin", weight=ft.FontWeight.BOLD, size=18, color="#FFFFFF")),
            ft.DataColumn(label=texto_estilizado("Col.", weight=ft.FontWeight.BOLD, size=18, color="#FFFFFF")),
        ],
        rows=[],
    )

    mensaje_sin_tokens = texto_estilizado(
        'Presiona "Compilar" para ver el flujo léxico.',
        size=15,
        color="#94A3B8",
    )

    contenedor_tabla_lexico = ft.Column(
        controls=[mensaje_sin_tokens],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    def actualizar_tabla_tokens(tokens: list[tuple[str, str, int, int]]):
        tabla_lexico.rows.clear()
        for tipo, lexema, linea, col in tokens:
            tabla_lexico.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(texto_estilizado(str(tipo), size=17, weight=ft.FontWeight.BOLD, color="#34D399")),
                        ft.DataCell(texto_estilizado(str(lexema), size=17, color="#F8FAFC")),
                        ft.DataCell(texto_estilizado(str(linea), size=17, color="#CBD5E1")),
                        ft.DataCell(texto_estilizado(str(col), size=17, color="#CBD5E1")),
                    ]
                )
            )
        if tabla_lexico.rows:
            contenedor_tabla_lexico.controls = [
                ft.Row(
                    controls=[tabla_lexico],
                    alignment=ft.MainAxisAlignment.CENTER,
                    scroll=ft.ScrollMode.AUTO,
                )
            ]
        else:
            contenedor_tabla_lexico.controls = [mensaje_sin_tokens]

    def cargar_archivo(e):
        ruta_archivo = filedialog.askopenfilename(
            title="Seleccionar archivo .fi",
            filetypes=[
                ("Archivos FI-Lang (*.fi)", "*.fi"),
                ("Archivos de texto (*.txt)", "*.txt"),
                ("Todos los archivos", "*.*"),
            ],
        )
        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as f:
                    txt_editor.value = f.read()
            except UnicodeDecodeError:
                with open(ruta_archivo, "r", encoding="latin-1") as f:
                    txt_editor.value = f.read()
            except Exception as err:
                estado_archivo.value = f"Error al cargar: {err}"
                estado_archivo.color = "#F87171"
                page.update()
                return

            nombre = ruta_archivo.split("\\")[-1].split("/")[-1]
            estado_archivo.value = f"Archivo cargado: {nombre}"
            estado_archivo.color = "#34D399"
            actualizar_tabla_tokens([])
            page.update()

    def crear_estilo_boton(bg_color: str, fg_color: str = "#FFFFFF", border_color: str | None = None):
        return ft.ButtonStyle(
            bgcolor=bg_color,
            color=fg_color,
            padding=ft.Padding(24, 14, 24, 14),
            shape=ft.RoundedRectangleBorder(radius=10),
            side=ft.BorderSide(1.5, border_color) if border_color else None,
            animation_duration=180,
        )

    def animar_hover(e: ft.ControlEvent):
        e.control.offset = ft.Offset(0, -0.08) if e.data == "true" else ft.Offset(0, 0)
        e.control.update()

    # --- PANEL IZQUIERDO ---
    txt_editor = ft.TextField(
        multiline=True,
        expand=True,
        bgcolor="#1E293B",
        border_color="#38BDF8",
        focused_border_color="#22D3EE",
        cursor_color="#22D3EE",
        hint_text="Escribe tu código aquí o carga un archivo .fi...",
        hint_style=ft.TextStyle(
            color="#94A3B8",
            font_family=FUENTE,
            font_family_fallback=FALLBACK_FUENTES,
        ),
        text_style=ft.TextStyle(
            font_family=FUENTE,
            font_family_fallback=FALLBACK_FUENTES,
            size=16,
            color="#F8FAFC",
        ),
    )

    btn_cargar = ft.Button(
        content=texto_estilizado("Cargar .fi", size=20, weight=ft.FontWeight.BOLD),
        style=crear_estilo_boton("#2563EB", "#FFFFFF", "#60A5FA"),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
        on_click=cargar_archivo,
    )
    btn_compilar = ft.Button(
        content=texto_estilizado("Compilar", size=20, weight=ft.FontWeight.BOLD),
        style=crear_estilo_boton("#059669", "#FFFFFF", "#34D399"),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
    )
    btn_exportar = ft.Button(
        content=texto_estilizado("Exportar .tac", size=20, weight=ft.FontWeight.BOLD),
        style=crear_estilo_boton("#D97706", "#FFFFFF", "#FBBF24"),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
    )

    fila_botones_izq = ft.Row(
        controls=[btn_cargar, btn_compilar, btn_exportar],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20,
    )

    left_panel = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        texto_estilizado("Editor de texto", weight=ft.FontWeight.BOLD, size=22, color="#38BDF8"),
                        estado_archivo,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                txt_editor,
                fila_botones_izq,
            ],
            expand=True,
            spacing=14,
        ),
        bgcolor="#111827",
        expand=True,
        padding=16,
        border_radius=12,
        animate=ft.Animation(250, ft.AnimationCurve.EASE_OUT),
    )

    # --- PANEL DERECHO ---
    vista_lexico = ft.Container(
        content=contenedor_tabla_lexico,
        padding=20,
        expand=True,
    )

    ast_imagen = ft.Image(src="", visible=False)
    vista_ast = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[ast_imagen],
                    scroll=ft.ScrollMode.AUTO,
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            ],
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        ),
        padding=20,
        expand=True,
    )

    tac_consola = ft.TextField(
        multiline=True,
        read_only=True,
        expand=True,
        bgcolor="#1E293B",
        border_color="#2DD4BF",
        value="Aquí aparecerá el código TAC generado o los errores léxicos/sintácticos.",
        text_style=ft.TextStyle(
            font_family=FUENTE,
            font_family_fallback=FALLBACK_FUENTES,
            size=15,
            color="#F8FAFC",
        ),
    )
    vista_tac = ft.Container(
        content=tac_consola,
        padding=20,
        expand=True,
    )

    contenedor_vista = ft.Container(
        content=vista_lexico,
        expand=True,
        opacity=1.0,
        offset=ft.Offset(0, 0),
        animate_opacity=ft.Animation(180, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.Animation(180, ft.AnimationCurve.EASE_OUT),
    )

    btn_tab_lexico = ft.Button(
        content=texto_estilizado("Flujo léxico", size=20, weight=ft.FontWeight.BOLD),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
    )
    btn_tab_ast = ft.Button(
        content=texto_estilizado("AST", size=20, weight=ft.FontWeight.BOLD),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
    )
    btn_tab_tac = ft.Button(
        content=texto_estilizado("TAC", size=20, weight=ft.FontWeight.BOLD),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
        on_hover=animar_hover,
    )

    def actualizar_estado_tabs(activa: str):
        btn_tab_lexico.style = crear_estilo_boton(
            "#0EA5E9" if activa == "lexico" else "#1E293B",
            "#FFFFFF" if activa == "lexico" else "#7DD3FC",
            "#38BDF8",
        )
        btn_tab_ast.style = crear_estilo_boton(
            "#7C3AED" if activa == "ast" else "#1E293B",
            "#FFFFFF" if activa == "ast" else "#C4B5FD",
            "#A78BFA",
        )
        btn_tab_tac.style = crear_estilo_boton(
            "#0D9488" if activa == "tac" else "#1E293B",
            "#FFFFFF" if activa == "tac" else "#5EEAD4",
            "#2DD4BF",
        )

    async def cambiar_pestana(e, nombre: str):
        contenedor_vista.opacity = 0.0
        contenedor_vista.offset = ft.Offset(0.03, 0)
        page.update()
        await asyncio.sleep(0.09)

        if nombre == "lexico":
            contenedor_vista.content = vista_lexico
        elif nombre == "ast":
            contenedor_vista.content = vista_ast
        elif nombre == "tac":
            contenedor_vista.content = vista_tac

        actualizar_estado_tabs(nombre)
        contenedor_vista.opacity = 1.0
        contenedor_vista.offset = ft.Offset(0, 0)
        page.update()

    btn_tab_lexico.on_click = lambda e: page.run_task(cambiar_pestana, e, "lexico")
    btn_tab_ast.on_click = lambda e: page.run_task(cambiar_pestana, e, "ast")
    btn_tab_tac.on_click = lambda e: page.run_task(cambiar_pestana, e, "tac")
    actualizar_estado_tabs("lexico")

    barra_pestanas = ft.Row(
        controls=[btn_tab_lexico, btn_tab_ast, btn_tab_tac],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=16,
    )

    right_panel = ft.Container(
        content=ft.Column(
            controls=[
                barra_pestanas,
                ft.Divider(height=1, color="#334155"),
                contenedor_vista,
            ],
            expand=True,
            spacing=12,
        ),
        bgcolor="#111827",
        expand=True,
        padding=16,
        border_radius=12,
        animate=ft.Animation(250, ft.AnimationCurve.EASE_OUT),
    )

    layout = ft.Row(
        controls=[
            left_panel,
            ft.VerticalDivider(width=2, color="#334155"),
            right_panel,
        ],
        expand=True,
        spacing=12,
    )

    page.add(layout)


if __name__ == "__main__":
    ft.run(main)