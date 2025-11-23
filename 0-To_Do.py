import flet as ft
import os

if not os.path.exists("tareas.txt"):
    with open("tareas.txt", "w") as configuraciones:
        pass


if not os.path.exists("tareas_completadas.txt"):
    with open("tareas_completadas.txt", "w") as configuraciones:
        pass

archivar_tareas = []
with open("tareas.txt", "r+") as arc:
    for linea in arc.readlines():
        if linea != "" and linea != "\n":
            archivar_tareas.append(linea)

archivar_tareas_completadas = []
with open("tareas_completadas.txt", "r+") as arc:
    for linea in arc.readlines():
        if linea != "" and linea != "\n":
            archivar_tareas_completadas.append(linea)


def main(page: ft.Page):
    page.title = "To-Do List"
    page.bgcolor = ft.Colors.BLUE_GREY_800
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK
    page.window.icon = r"D:\Programacion\Python\Flet\To-Do\favicon.ico"

    page.window.width = 600

    page.window.height = 680

    page.window.resizable = False
    page.window.maximizable = False

    global archivar_tareas
    global archivar_tareas_completadas
    tareas = []
    completadas = []

    def alerta(titulo, pregunta, accion, *parametros) -> None:

        def respuesta(e):
            dialog.open = False

            if e.control.text == "Si":
                accion(*parametros)
            page.update()

        dialog = ft.AlertDialog(
            title=ft.Text(value=titulo),
            content=ft.Text(value=pregunta),
            actions=[
                ft.TextButton("Si", on_click=respuesta),
                ft.TextButton("No", on_click=respuesta),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            modal=True,
        )

        dialog.open = True

        page.overlay.append(dialog)
        page.update()

    def modificar_tarea(elemento: ft.TextField, cancelar, completar):
        elemento.read_only = not elemento.read_only

        if elemento.read_only == True:

            contador = 0
            for tarea in tareas:
                if tarea.controls[0] == elemento:
                    indice = contador
                else:
                    contador += 1
            else:
                archivar_tareas[indice] = elemento.value + "\n"

            elemento.bgcolor = page.bgcolor
            cancelar.disabled = False
            completar.disabled = False

        else:
            elemento.bgcolor = ft.Colors.BLUE_GREY_700
            cancelar.disabled = True
            completar.disabled = True

        page.update()

    def eliminar_tarea(fila: ft.Row):
        global archivar_tareas
        tareas.remove(fila)
        archivar_tareas.remove(fila.controls[0].value + "\n")
        actualizar_listado()
        page.update()

    def eliminar_tarea_completada(fila):
        global archivar_tareas_completadas
        archivar_tareas_completadas.remove(fila.controls[0].value + "\n")
        completadas.remove(fila)
        actualizar_listado_completadas()

    def completar_tarea(fila: ft.Row, pendiente):
        fila.controls[0].read_only = True

        fila_completada = ft.Row(
            [
                fila.controls[0],
                ft.IconButton(
                    icon=ft.Icons.CANCEL,
                    on_click=lambda x: alerta(
                        "Eliminar tarea completada",
                        "¿Estas seguro de que deseas eliminar la tarea completada?",
                        eliminar_tarea_completada,
                        fila_completada,
                    ),
                ),
            ]
        )

        if fila.controls[0].value != "" and fila.controls[0].value != "\n":
            global archivar_tareas_completadas
            archivar_tareas_completadas.append(fila.controls[0].value + "\n")

        completadas.append(fila_completada)
        if pendiente:
            eliminar_tarea(fila)

        actualizar_listado_completadas()

    def actualizar_listado():
        listado.controls.clear()

        for tarea in tareas:
            listado.controls.append(tarea)

        page.update()

    def actualizar_listado_completadas():
        listado_completadas.controls.clear()

        for tarea in completadas:
            listado_completadas.controls.append(tarea)

        page.update()

    tarea_nueva = ft.TextField(
        width=415,
        hint_text="Escribe una tarea",
        hint_style=ft.TextStyle(
            color=ft.Colors.BLUE_GREY_600,
            italic=True,
        ),
    )
    boton_tarea_nueva = ft.ElevatedButton(
        text="Crear tarea",
        on_click=lambda x: crear_tarea(tarea_nueva.value),
        width=130,
        height=40,
    )

    def crear_tarea(valor):
        if valor == "" or valor == "\n":

            tarea_nueva.hint_style = ft.TextStyle(color=ft.Colors.RED_400)
            page.update()
            return

        tarea_nueva.hint_style = ft.TextStyle(color=ft.Colors.BLUE_GREY_600)
        page.update()

        texto = ft.TextField(valor, read_only=True, width=415)

        cambiar = ft.IconButton(
            icon=ft.Icons.CHANGE_HISTORY,
            on_click=lambda x: modificar_tarea(texto, cancelar, completar),
        )
        cancelar = ft.IconButton(
            icon=ft.Icons.CANCEL,
            on_click=lambda x: alerta(
                "Eliminar tarea",
                "¿Estas seguro de que deseas eliminar la tarea?",
                eliminar_tarea,
                fila,
            ),
        )
        completar = ft.IconButton(
            icon=ft.Icons.MARK_CHAT_READ,
            on_click=lambda x: alerta(
                "Completar tarea",
                "¿Estas seguro de que deseas completar la tarea?",
                completar_tarea,
                fila,
                True,
            ),
        )
        fila = ft.Row(
            controls=[texto, cambiar, cancelar, completar],
        )
        tareas.append(fila)

        if valor != "" and valor != "\n":
            global archivar_tareas
            archivar_tareas.append(tarea_nueva.value + "\n")

        tarea_nueva.value = ""
        actualizar_listado()

    listado = ft.ListView(spacing=5, auto_scroll=True)
    listado_completadas = ft.ListView(spacing=5, auto_scroll=True)

    recuadro_tareas = ft.Container(content=listado, expand=1)

    recuadro_tareas_completadas = ft.Container(
        content=listado_completadas,
        expand=1,
    )

    def cambiar_tema(event):

        if switch.value == False:
            page.theme_mode = ft.ThemeMode.LIGHT
            page.bgcolor = ft.Colors.BLUE_GREY_400
        else:
            page.theme_mode = ft.ThemeMode.DARK
            page.bgcolor = ft.Colors.BLUE_GREY_800
        page.update()

    switch = ft.Switch(value=True, on_change=cambiar_tema)

    configuraciones = ft.Column(
        [
            ft.Row(
                [
                    ft.Text("Modo oscuro: "),
                    switch,
                ]
            )
        ]
    )

    contenido_pestaña1 = ft.Column(
        controls=[
            ft.Text("Tareas Pendientes", size=30),
            ft.Divider(height=10, color=page.bgcolor),
            recuadro_tareas,
            ft.Divider(height=10, color=page.bgcolor),
            ft.Row(
                controls=[tarea_nueva, boton_tarea_nueva],
            ),
        ],
    )

    contenido_pestaña2 = ft.Column(
        controls=[
            ft.Text("Tareas Completadas", size=30),
            ft.Divider(height=10, color=page.bgcolor),
            recuadro_tareas_completadas,
            ft.Divider(height=10, color=page.bgcolor),
        ],
    )

    contenido_pestaña3 = ft.Column(
        controls=[
            ft.Text("Configuraciones", size=30),
            ft.Divider(height=10, color=page.bgcolor),
            configuraciones,
            ft.Divider(height=10, color=page.bgcolor),
        ],
    )

    pestañas = ft.Tabs(
        [
            ft.Tab(icon=ft.Icons.TIMER, content=contenido_pestaña1),
            ft.Tab(icon=ft.Icons.MARK_CHAT_READ, content=contenido_pestaña2),
            ft.Tab(icon=ft.Icons.SETTINGS, content=contenido_pestaña3),
        ],
        expand=1,
        animation_duration=1,
    )

    for t in archivar_tareas:
        r = t.replace("\n", "")
        crear_tarea(r)
        archivar_tareas.pop()

    for t in archivar_tareas_completadas:
        r = t.replace("\n", "")
        texto = ft.TextField(r, read_only=True, width=415)
        cambiar = ft.IconButton(
            icon=ft.Icons.CHANGE_HISTORY,
            on_click=lambda x: modificar_tarea(texto),
        )
        cancelar = ft.IconButton(
            icon=ft.Icons.CANCEL,
            on_click=lambda x: eliminar_tarea(fila),
        )
        completar = ft.IconButton(
            icon=ft.Icons.MARK_CHAT_READ,
            on_click=lambda x: completar_tarea(fila, True),
        )

        fila = ft.Row(
            controls=[texto, cambiar, cancelar, completar],
        )
        if r != "":
            completar_tarea(fila, False)
        archivar_tareas_completadas.pop()

    page.add(ft.Text("To-Do List", size=42), pestañas)


ft.app(target=main, view=ft.AppView.FLET_APP, assets_dir="")

with open("tareas.txt", "w") as archivo_tareas:
    archivo_tareas.writelines(archivar_tareas)


with open("tareas_completadas.txt", "w") as archivo_tareas_completadas:
    archivo_tareas_completadas.writelines(archivar_tareas_completadas)
