import flet as ft
from database import Database
import main # Importamos el módulo principal

def main_login(page: ft.Page):
    db = Database()

    page.title = "Softmoon AnalyTICS - Login"
    page.window_width = 1000
    page.window_height = 650
    page.bgcolor = "#000000"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK

    # CAMPOS
    email = ft.TextField(
        width=320,
        height=50,
        label="Usuario",
        border_radius=10,
        filled=True,
        bgcolor="#121212",
        border_color="#F40009",
        color="white",
        prefix_icon=ft.Icons.PERSON
    )

    password = ft.TextField(
        width=320,
        height=50,
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        border_radius=10,
        filled=True,
        bgcolor="#121212",
        border_color="#F40009",
        color="white",
        prefix_icon=ft.Icons.LOCK
    )

    # LÓGICA DE INICIO DE SESIÓN
    def iniciar_sesion(e):
        usuario_txt = email.value.strip()
        pass_txt = password.value.strip()

        if not usuario_txt or not pass_txt:
            mostrar_notificacion("Por favor, ingresa tu usuario y contraseña", error=True)
            return

        # Validación con base de datos
        exito, datos_usuario = db.autenticar_usuario(usuario_txt, pass_txt)
        
        if exito:
            page.clean() # Limpia la pantalla de login
            main.panel_principal(page, datos_usuario) # Carga el panel principal
        else:
            mostrar_notificacion("Credenciales incorrectas", error=True)

    def mostrar_notificacion(mensaje, error=False):
        color = ft.colors.RED_400 if error else ft.colors.GREEN_400
        page.snack_bar = ft.SnackBar(ft.Text(mensaje, color="white"), bgcolor=color)
        page.snack_bar.open = True
        page.update()

    # BOTÓN LOGIN
    login_button = ft.Container(
        content=ft.ElevatedButton(
            "INICIAR SESIÓN",
            width=320,
            height=45,
            style=ft.ButtonStyle(
                bgcolor="#F40009",
                color="white",
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            on_click=iniciar_sesion # Conectado a la función
        ),
        animate=ft.Animation(300, "ease") 
    )

    login_card = ft.Container(
        width=420,
        padding=40,
        border_radius=20,
        bgcolor="#000000",
        shadow=ft.BoxShadow(
            blur_radius=40,
            spread_radius=1,
            color="#4a0000", 
            offset=ft.Offset(0,15)
        ),
    
        animate=ft.Animation(600, "easeOut"),

        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.AUTO_GRAPH,
                    size=70,
                    color="#F40009"
                ),

                ft.Text(
                    "Tienda 'LA LUPITA'",
                    size=26,
                    weight="bold",
                    color="white"
                ),

                ft.Text(
                    "Accede a tu panel",
                    size=14,
                    color="#B8B0B0"
                ),

                ft.Container(height=10),

                email,
                password,

                ft.Row(
                    [
                        ft.Checkbox(label="Recordarme"),
                        ft.TextButton("¿Olvidaste tu contraseña?", style=ft.ButtonStyle(color="#B8B0B0"))
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    width=320
                ),

                login_button
            ],

            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

    background = ft.Container(
        expand=True,
        gradient=ft.LinearGradient(
            colors=["#000000", "#0a0000", "#240000"], 
        ),
        content=ft.Row(
            [
                ft.Container(expand=1),
                login_card,
                ft.Container(expand=1)
            ],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

    page.add(background)

if __name__ == "__main__":
    ft.app(target=main_login)