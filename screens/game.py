import flet as ft
import time
import threading
from sudoku_logic import SudokuLogic

class GameView(ft.View):
    def __init__(self, page: ft.Page, difficulty: str):
        super().__init__(route=f"/game/{difficulty}")
        self.page = page
        self.difficulty = difficulty
        self.logic = SudokuLogic()
        self.puzzle, self.solution = self.logic.generate_puzzle(self.difficulty)
        
        self.selected_cell = None
        self.cells = {} # mapping (row, col) to Container
        self.start_time = time.time()
        self.is_running = True
        
        self.timer_text = ft.Text("00:00", size=24, weight=ft.FontWeight.BOLD, color=ft.colors.CYAN_300)
        self.timer_display = ft.Container(
            content=ft.Row([ft.Icon(ft.icons.TIMER, color=ft.colors.CYAN_300), self.timer_text], alignment=ft.MainAxisAlignment.CENTER),
            padding=ft.padding.symmetric(horizontal=15, vertical=5),
            bgcolor=ft.colors.BLUE_GREY_900,
            border_radius=20,
            border=ft.border.all(1, ft.colors.CYAN_700)
        )
        
        self.build_ui()
        
        # Start timer thread
        self.timer_thread = threading.Thread(target=self.update_timer, daemon=True)
        self.timer_thread.start()

    def update_timer(self):
        while self.is_running:
            try:
                elapsed = int(time.time() - self.start_time)
                mins, secs = divmod(elapsed, 60)
                self.timer_text.value = f"{mins:02d}:{secs:02d}"
                if self.timer_text.page:
                    self.timer_text.update()
            except Exception:
                pass
            time.sleep(1)

    def build_ui(self):
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.padding = 20

        # Header
        header = ft.Row(
            [
                ft.IconButton(ft.icons.ARROW_BACK, on_click=self.go_back),
                ft.Text(f"{self.difficulty} Difficulty", size=20, weight=ft.FontWeight.BOLD),
                self.timer_display
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

        # Board
        board_container = ft.Container(
            content=self.create_board(),
            padding=5,
            bgcolor=ft.colors.BLUE_GREY_900,
            border_radius=10,
            border=ft.border.all(2, ft.colors.BLUE_400)
        )

        # Number Pad
        numpad = self.create_numpad()

        # Action Buttons
        actions = ft.Row(
            [
                ft.ElevatedButton("Erase", icon=ft.icons.BACKSPACE, on_click=self.erase_cell),
                ft.ElevatedButton("Hint", icon=ft.icons.LIGHTBULB, on_click=self.give_hint),
                ft.ElevatedButton("Check", icon=ft.icons.CHECK_CIRCLE, on_click=self.check_win),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        )

        self.controls = [
            header,
            ft.Container(height=20),
            board_container,
            ft.Container(height=20),
            numpad,
            ft.Container(height=10),
            actions
        ]

    def create_board(self):
        board_column = ft.Column(spacing=2)
        for r in range(9):
            row_controls = []
            for c in range(9):
                val = self.puzzle[r][c]
                is_fixed = val != 0
                
                # Determine border thickness for 3x3 grid effect
                top = 2 if r % 3 == 0 else 0.5
                left = 2 if c % 3 == 0 else 0.5
                bottom = 2 if r == 8 else 0.5
                right = 2 if c == 8 else 0.5
                
                text_color = ft.colors.WHITE if is_fixed else ft.colors.BLUE_200
                
                cell_text = ft.Text(
                    str(val) if val != 0 else "",
                    size=20,
                    weight=ft.FontWeight.BOLD if is_fixed else ft.FontWeight.NORMAL,
                    color=text_color
                )
                
                cell_container = ft.Container(
                    content=cell_text,
                    width=35,
                    height=35,
                    alignment=ft.alignment.center,
                    bgcolor=ft.colors.GREY_800 if is_fixed else ft.colors.GREY_900,
                    border=ft.border.Border(
                        top=ft.border.BorderSide(top, ft.colors.BLUE_GREY_400),
                        left=ft.border.BorderSide(left, ft.colors.BLUE_GREY_400),
                        bottom=ft.border.BorderSide(bottom, ft.colors.BLUE_GREY_400),
                        right=ft.border.BorderSide(right, ft.colors.BLUE_GREY_400),
                    ),
                    on_click=self.cell_clicked,
                    data={"r": r, "c": c, "fixed": is_fixed}
                )
                self.cells[(r, c)] = cell_container
                row_controls.append(cell_container)
            board_column.controls.append(ft.Row(row_controls, spacing=2, alignment=ft.MainAxisAlignment.CENTER))
        return board_column

    def create_numpad(self):
        numpad_col = ft.Column(spacing=10, alignment=ft.MainAxisAlignment.CENTER)
        nums = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9]
        ]
        for row_nums in nums:
            row_controls = []
            for n in row_nums:
                btn = ft.ElevatedButton(
                    str(n), 
                    width=50, 
                    height=50,
                    style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=0),
                    on_click=lambda e, num=n: self.input_number(num)
                )
                row_controls.append(btn)
            numpad_col.controls.append(ft.Row(row_controls, alignment=ft.MainAxisAlignment.CENTER))
        return numpad_col

    def cell_clicked(self, e):
        data = e.control.data
        if data["fixed"]: return
        
        # Reset previous selection
        if self.selected_cell:
            r, c = self.selected_cell
            self.cells[(r, c)].bgcolor = ft.colors.GREY_900
            self.cells[(r, c)].update()

        self.selected_cell = (data["r"], data["c"])
        e.control.bgcolor = ft.colors.BLUE_900
        e.control.update()

    def input_number(self, num):
        if not self.selected_cell: return
        r, c = self.selected_cell
        self.puzzle[r][c] = num
        self.cells[(r, c)].content.value = str(num)
        
        # Check if wrong immediately (optional feature for premium feel)
        if self.puzzle[r][c] != self.solution[r][c]:
            self.cells[(r, c)].content.color = ft.colors.RED_400
        else:
            self.cells[(r, c)].content.color = ft.colors.BLUE_200
            
        self.cells[(r, c)].update()
        
        # Auto check win condition if board is full
        if all(self.puzzle[i][j] != 0 for i in range(9) for j in range(9)):
            self.check_win(None)

    def erase_cell(self, e):
        if not self.selected_cell: return
        r, c = self.selected_cell
        self.puzzle[r][c] = 0
        self.cells[(r, c)].content.value = ""
        self.cells[(r, c)].update()

    def give_hint(self, e):
        if not self.selected_cell: return
        r, c = self.selected_cell
        correct_val = self.solution[r][c]
        self.input_number(correct_val)

    def check_win(self, e):
        if self.logic.check_win(self.puzzle):
            self.is_running = False
            elapsed = int(time.time() - self.start_time)
            stars, msg = self.logic.calculate_score(self.difficulty, elapsed)
            
            # Show win dialog
            star_icons = ft.Row([ft.Icon(ft.icons.STAR, color=ft.colors.AMBER) for _ in range(stars)], alignment=ft.MainAxisAlignment.CENTER)
            
            dlg = ft.AlertDialog(
                title=ft.Text("Puzzle Solved!"),
                content=ft.Column([
                    star_icons,
                    ft.Container(height=10),
                    ft.Text("Total Time Taken", size=16, color=ft.colors.WHITE70),
                    ft.Text(self.timer_text.value, size=40, weight=ft.FontWeight.BOLD, color=ft.colors.CYAN_400),
                    ft.Container(height=10),
                    ft.Text(msg, text_align=ft.TextAlign.CENTER, size=16)
                ], tight=True, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                actions=[
                    ft.TextButton("Play Again", on_click=lambda _: self.page.go("/")),
                ],
                actions_alignment=ft.MainAxisAlignment.CENTER
            )
            self.page.dialog = dlg
            dlg.open = True
            self.page.update()
        else:
            # Show error snackbar
            self.page.snack_bar = ft.SnackBar(ft.Text("There are errors on the board! Keep trying."))
            self.page.snack_bar.open = True
            self.page.update()

    def go_back(self, e):
        self.is_running = False
        self.page.go("/")
