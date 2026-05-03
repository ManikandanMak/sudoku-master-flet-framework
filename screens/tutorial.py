import flet as ft

class TutorialView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/tutorial")
        self.page = page
        
        self.build_ui()

    def build_ui(self):
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.padding = 20
        
        header = ft.Row(
            [
                ft.IconButton(ft.icons.ARROW_BACK, on_click=lambda _: self.page.go("/")),
                ft.Text("Sudoku Academy", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(width=40) # Spacer to center text
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

        tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            tabs=[
                ft.Tab(
                    text="Beginners",
                    icon=ft.icons.CHILD_CARE,
                    content=self.build_beginner_content()
                ),
                ft.Tab(
                    text="Advanced",
                    icon=ft.icons.PSYCHOLOGY,
                    content=self.build_advanced_content()
                )
            ],
            expand=1,
        )

        self.controls = [
            header,
            ft.Container(height=20),
            tabs
        ]

    def build_beginner_content(self):
        return ft.ListView(
            expand=1,
            spacing=10,
            padding=20,
            controls=[
                ft.Text("The Rules of Sudoku", size=20, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_400),
                ft.Text("Sudoku is played on a grid of 9 x 9 spaces. Within the rows and columns are 9 'squares' (made up of 3 x 3 spaces).", size=16),
                ft.Text("1. Rows", weight=ft.FontWeight.BOLD),
                ft.Text("Every row of 9 numbers must include all digits 1 through 9 in any order. No duplicate numbers are allowed in any row."),
                ft.Text("2. Columns", weight=ft.FontWeight.BOLD),
                ft.Text("Every column of 9 numbers must include all digits 1 through 9 in any order. No duplicate numbers are allowed in any column."),
                ft.Text("3. 3x3 Squares", weight=ft.FontWeight.BOLD),
                ft.Text("Every 3x3 square must include all digits 1 through 9. No duplicate numbers are allowed within the square."),
                ft.Divider(height=20, color=ft.colors.BLUE_GREY_800),
                ft.Text("Basic Strategy: Scanning", size=20, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_400),
                ft.Text("The easiest way to start a Sudoku puzzle is to scan rows and columns within each triple-box area, looking for a specific number. If a number appears in two rows of a triple-box, you know it must appear in the third row of the remaining box.")
            ]
        )

    def build_advanced_content(self):
        return ft.ListView(
            expand=1,
            spacing=10,
            padding=20,
            controls=[
                ft.Text("Advanced Techniques", size=20, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_400),
                ft.Text("For well-versed players looking to tackle Hard and Expert puzzles.", size=16, italic=True),
                ft.Divider(height=10, color=ft.colors.TRANSPARENT),
                
                ft.Text("1. Naked Pairs", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("If you find two cells in a row, column, or block that can only contain the exact same two candidates, you can eliminate those candidates from all other cells in that same row, column, or block."),
                
                ft.Divider(height=20, color=ft.colors.BLUE_GREY_800),
                
                ft.Text("2. Hidden Singles", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("Often a cell has multiple candidates (penciled-in numbers), but upon closer inspection, one of those candidates can only go in that specific cell for a given block, row, or column. That candidate is the 'Hidden Single'."),
                
                ft.Divider(height=20, color=ft.colors.BLUE_GREY_800),
                
                ft.Text("3. X-Wing", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("When there are only two possible cells for a value in each of two different rows, and these cells lie in the same columns, then all other candidates for this value in the columns can be eliminated. (This also applies when swapping rows and columns)."),
                
                ft.Divider(height=20, color=ft.colors.BLUE_GREY_800),
                
                ft.Text("4. Swordfish", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("An extension of the X-Wing to three rows and three columns. If a candidate is restricted to the same three columns across three different rows, you can eliminate that candidate from all other cells in those columns.")
            ]
        )
