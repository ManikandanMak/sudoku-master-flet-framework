import flet as ft

class HomeView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/")
        self.page = page
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
        self.bg_color = "#121212"
        
        # Difficulty Selector Dialog
        self.difficulty_dropdown = ft.Dropdown(
            width=200,
            options=[
                ft.dropdown.Option("Easy"),
                ft.dropdown.Option("Medium"),
                ft.dropdown.Option("Hard"),
            ],
            value="Medium",
            label="Select Difficulty"
        )
        
        self.start_dialog = ft.AlertDialog(
            title=ft.Text("Start Game"),
            content=self.difficulty_dropdown,
            actions=[
                ft.TextButton("Play", on_click=self.start_game),
                ft.TextButton("Cancel", on_click=self.close_dialog)
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

        # Title
        title = ft.Text(
            "SUDOKU",
            size=60,
            weight=ft.FontWeight.BOLD,
            color=ft.colors.BLUE_400,
            style=ft.TextStyle(
                shadow=ft.BoxShadow(
                    spread_radius=1, blur_radius=15,
                    color=ft.colors.BLUE_700,
                    offset=ft.Offset(0, 0)
                )
            )
        )
        subtitle = ft.Text("MASTER", size=30, weight=ft.FontWeight.W_300, color=ft.colors.WHITE70)

        # Buttons
        play_btn = self.create_button("PLAY", ft.icons.PLAY_ARROW, self.open_start_dialog)
        tutorial_btn = self.create_button("TUTORIAL", ft.icons.SCHOOL, lambda _: self.page.go("/tutorial"))
        quit_btn = self.create_button("QUIT", ft.icons.EXIT_TO_APP, lambda _: self.page.window_destroy())

        menu_column = ft.Column(
            controls=[
                ft.Container(height=50),
                title,
                subtitle,
                ft.Container(height=50),
                play_btn,
                ft.Container(height=10),
                tutorial_btn,
                ft.Container(height=10),
                quit_btn,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        )

        self.controls = [menu_column]

    def create_button(self, text, icon, on_click):
        return ft.ElevatedButton(
            content=ft.Row(
                [ft.Icon(icon), ft.Text(text, size=20, weight=ft.FontWeight.BOLD)],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            width=250,
            height=60,
            on_click=on_click,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
                bgcolor={"": ft.colors.BLUE_800, ft.MaterialState.HOVERED: ft.colors.BLUE_600},
                color=ft.colors.WHITE,
                elevation=5
            )
        )

    def open_start_dialog(self, e):
        self.page.dialog = self.start_dialog
        self.start_dialog.open = True
        self.page.update()

    def close_dialog(self, e):
        self.start_dialog.open = False
        self.page.update()

    def start_game(self, e):
        self.start_dialog.open = False
        self.page.update()
        difficulty = self.difficulty_dropdown.value
        self.page.go(f"/game/{difficulty}")
