from textual.widgets import Static
import random
from rich.text import Text

class MatrixRain(Static):
    """A widget that simulates the Matrix digital rain effect."""
    
    def on_mount(self) -> None:
        self.drops = []
        self.set_interval(0.08, self.update_rain) 

    def update_rain(self) -> None:
        # 1. Try to get widget size
        w, h = self.size
        
        # 2. Fallback: If widget says 0, ask the whole App Screen for size
        if w == 0 or h == 0:
            w, h = self.screen.size
        
        # 3. If STILL 0 (minimized?), give up for this frame
        if w == 0 or h == 0:
            return

        # Initialize drops
        num_columns = w // 2
        if len(self.drops) != num_columns:
            self.drops = [random.randint(-20, h) for _ in range(num_columns)]

        # Move drops
        for i in range(len(self.drops)):
            self.drops[i] += 1
            if self.drops[i] > h:
                self.drops[i] = random.randint(-20, 0)

        # Build Frame
        screen_lines = [[" " for _ in range(w)] for _ in range(h)]
        
        for col_idx, drop_row in enumerate(self.drops):
            real_col = col_idx * 2 
            if real_col >= w: continue

            length = 8
            for i in range(length):
                y = drop_row - i
                if 0 <= y < h:
                    char = "1" if random.random() > 0.5 else "0"
                    if i == 0:
                        screen_lines[y][real_col] = f"[bold white]{char}[/]"
                    elif i < 4:
                        screen_lines[y][real_col] = f"[bright_green]{char}[/]"
                    else:
                        screen_lines[y][real_col] = f"[green]{char}[/]"

        self.update(Text.from_markup("\n".join(["".join(line) for line in screen_lines])))