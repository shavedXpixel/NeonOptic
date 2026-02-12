from textual.widgets import Static
import random
from rich.text import Text

class MatrixRain(Static):
    """A widget that simulates the Matrix digital rain effect."""
    
    def on_mount(self) -> None:
        """Initialize the rain drops."""
        self.drops = []
        # Update faster (0.08s) for smoother look
        self.set_interval(0.08, self.update_rain) 

    def update_rain(self) -> None:
        """Move the rain down and re-render."""
        # Get size directly from the widget's current render size
        w, h = self.size
        
        # If the widget hasn't loaded size yet, skip this frame
        if w == 0 or h == 0:
            return

        # Initialize drops if they don't match the width
        # (We use w // 2 to space them out so it's not too crowded)
        num_columns = w // 2
        if len(self.drops) != num_columns:
            self.drops = [random.randint(-20, h) for _ in range(num_columns)]

        # Move drops down
        for i in range(len(self.drops)):
            self.drops[i] += 1
            # Reset if it falls off screen
            if self.drops[i] > h:
                self.drops[i] = random.randint(-20, 0)

        # Build the frame
        # We create a grid of empty spaces
        screen_lines = [[" " for _ in range(w)] for _ in range(h)]
        
        for col_idx, drop_row in enumerate(self.drops):
            real_col = col_idx * 2 
            
            # Make sure we don't draw outside width
            if real_col >= w:
                continue

            # Draw the "trail" (Length 8)
            length = 8
            for i in range(length):
                y = drop_row - i
                if 0 <= y < h:
                    # Random binary character
                    char = "1" if random.random() > 0.5 else "0"
                    
                    # Styling: Head is White, Tail is Green
                    if i == 0:
                        screen_lines[y][real_col] = f"[bold white]{char}[/]"
                    elif i < 4:
                        screen_lines[y][real_col] = f"[bright_green]{char}[/]"
                    else:
                        screen_lines[y][real_col] = f"[green]{char}[/]"

        # Join it all into a Rich Text object
        final_output = "\n".join(["".join(line) for line in screen_lines])
        self.update(final_output)