import flet as ft

def main(page: ft.Page):
    page.title = "Sistema"
    page.window_width = 500
    page.window_height = 650

    usuarios = {}

    usuario_login = ft.TextField(label="Usuario", width=300)
    clave_login = ft.TextField(label="Contraseña", password=True, width=300)

    usuario_reg = ft.TextField(label="Nuevo usuario", width=300)
    clave_reg = ft.TextField(label="Nueva contraseña", password=True, width=300)

    mensaje = ft.Text("", color="red")

    def panel_principal(e=None):
        page.controls.clear()

        panel = ft.Column(
            [
                ft.Container(
                    content=ft.Text("Panel Principal", color="white", size=20),
                    bgcolor="grey",
                    padding=10,
                    width=450
                ),
                ft.Text("Bienvenido al Sistema", size=28, weight="bold"),
                ft.Text("Has iniciado sesión correctamente"),
                ft.Image(
                    src="panel.png",
                    width=400,
                    height=400
                ),
                ft.Row(
                    [
                        ft.IconButton(icon=ft.Icons.HOME),
                        ft.IconButton(icon=ft.Icons.SEARCH),
                        ft.IconButton(icon=ft.Icons.PERSON)
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_EVENLY
                )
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