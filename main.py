import flet as ft

def main(page: ft.Page):
    page.title = "Login"
    page.window_width = 500
    page.window_height = 650

    usuarios = {}

    usuario_login = ft.TextField(label="Usuario", width=300)
    clave_login = ft.TextField(label="Contraseña", password=True, width=300)

    usuario_reg = ft.TextField(label="Nuevo usuario", width=300)
    clave_reg = ft.TextField(label="Nueva contraseña", password=True, width=300)

    mensaje = ft.Text("")

    contenido = ft.Column()

    def cambiar(e):
        contenido.controls.clear()

        if page.navigation_bar.selected_index == 0:
            contenido.controls.append(ft.Text("Bienvenido al sistema"))

        elif page.navigation_bar.selected_index == 1:
            contenido.controls.append(ft.TextField(label="Buscar"))

        elif page.navigation_bar.selected_index == 2:
            contenido.controls.append(ft.Text("Usuario"))

        page.update()

    def panel_principal(e=None):
        page.controls.clear()

        page.navigation_bar = ft.NavigationBar(
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Inicio"),
                ft.NavigationBarDestination(icon=ft.Icons.SEARCH, label="Buscar"),
                ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Perfil"),
            ],
            on_change=cambiar
        )

        contenido.controls.clear()
        contenido.controls.append(ft.Text("Bienvenido al sistema"))

        panel = ft.Column(
            [
                ft.Container(
                    content=ft.Text("Panel Principal", color="white", size=20),
                    bgcolor="grey",
                    padding=10,
                    width=450
                ),
                contenido
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )

        page.add(panel)
        page.update()

    def login(e):
        u = usuario_login.value
        c = clave_login.value

        if u in usuarios and usuarios[u] == c:
            panel_principal()
        else:
            mensaje.value = "Usuario o contraseña incorrectos"
            page.update()

    def registrar(e):
        u = usuario_reg.value
        c = clave_reg.value

        if u == "" or c == "":
            mensaje.value = "Completa los campos"
        else:
            usuarios[u] = c
            panel_principal()

        page.update()

    def ir_registro(e):
        page.controls.clear()

        page.add(
            ft.Column(
                [
                    ft.Text("Registro", size=30, weight="bold"),
                    usuario_reg,
                    clave_reg,
                    ft.ElevatedButton("Registrarse", on_click=registrar),
                    ft.TextButton("Volver al login", on_click=volver_login),
                    mensaje
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

        page.update()

    def volver_login(e):
        page.controls.clear()
        pantalla_login()

    def pantalla_login():
        page.add(
            ft.Column(
                [
                    ft.Text("Inicio de Sesión", size=30, weight="bold"),
                    usuario_login,
                    clave_login,
                    ft.ElevatedButton("Iniciar sesión", on_click=login),
                    ft.TextButton("Registrarse", on_click=ir_registro),
                    mensaje
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )
        page.update()

    pantalla_login()

ft.app(target=main)