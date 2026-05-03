import flet as ft
from screens.home import HomeView
from screens.game import GameView
from screens.tutorial import TutorialView

def main(page: ft.Page):
    page.title = "Sudoku Master"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 400
    page.window_height = 800
    page.padding = 0
    page.fonts = {
        "RobotoSlab": "https://github.com/google/fonts/raw/main/apache/robotoslab/RobotoSlab%5Bwght%5D.ttf"
    }
    page.theme = ft.Theme(font_family="RobotoSlab")

    def route_change(e):
        page.views.clear()
        
        if page.route == "/":
            page.views.append(HomeView(page))
        elif page.route.startswith("/game"):
            # extract difficulty
            parts = page.route.split("/")
            difficulty = parts[-1] if len(parts) > 2 else "Medium"
            page.views.append(GameView(page, difficulty))
        elif page.route == "/tutorial":
            page.views.append(TutorialView(page))
            
        page.update()

    def view_pop(e):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    page.go(page.route)

if __name__ == "__main__":
    # Run in app mode (desktop) during dev. Later this is built for Android.
    ft.app(target=main)
