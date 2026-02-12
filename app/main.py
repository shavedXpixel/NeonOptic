import psutil
from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Header, Footer, Static, ProgressBar
from textual.reactive import reactive

class DashboardPanel(Static):
    """A generic panel widget."""
    def compose(self) -> ComposeResult:
        title_text = f"// {self.id.upper()} //"
        yield Static(title_text, classes="panel-title")
        
        # We use IDs to find these specific widgets later to update them
        if self.id == "cpu":
            yield Static("CPU Load:", classes="label")
            yield ProgressBar(total=100, show_eta=False, id="bar-cpu")
            yield Static("0%", id="val-cpu")
            
        elif self.id == "memory":
            yield Static("RAM Usage:", classes="label")
            yield ProgressBar(total=100, show_eta=False, id="bar-memory")
            yield Static("0%", id="val-memory")
            
        else:
            # Placeholder for Phase 3 panels
            yield Static("AWAITING MODULE CONNECTION...", id=f"content-{self.id}")

class NeonOpticApp(App):
    """The main application class."""
    
    CSS_PATH = "layout.tcss"
    BINDINGS = [("q", "quit", "Quit System")]

    def on_mount(self) -> None:
        """Called when app starts. Sets up the update timer."""
        # Update stats every 1 second (1.0)
        self.set_interval(1.0, self.update_stats)

    def update_stats(self) -> None:
        """Fetch system stats and update the UI."""
        
        # 1. Get CPU Stats
        cpu_percent = psutil.cpu_percent(interval=None)
        
        # 2. Get Memory Stats
        mem = psutil.virtual_memory()
        mem_percent = mem.percent
        
        # 3. Update CPU Widget
        # query_one finds the widget by ID
        try:
            self.query_one("#bar-cpu", ProgressBar).update(total=100, progress=cpu_percent)
            self.query_one("#val-cpu", Static).update(f"{cpu_percent}%")
            
            # Color Logic: Change bar color based on load
            bar_cpu = self.query_one("#bar-cpu", ProgressBar)
            if cpu_percent > 80:
                bar_cpu.styles.color = "red"
                bar_cpu.styles.background = "darkred"
            elif cpu_percent > 50:
                bar_cpu.styles.color = "yellow"
            else:
                bar_cpu.styles.color = "green"

        except Exception:
            pass # Widget might not be ready

        # 4. Update Memory Widget
        try:
            self.query_one("#bar-memory", ProgressBar).update(total=100, progress=mem_percent)
            self.query_one("#val-memory", Static).update(f"{mem_percent}% ({mem.used // (1024*1024)} MB)")
        except Exception:
            pass

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield Container(
            DashboardPanel(id="cpu"),
            DashboardPanel(id="memory"),
            DashboardPanel(id="network"),
            DashboardPanel(id="processes"),
            id="main-grid"
        )
        yield Footer()

if __name__ == "__main__":
    app = NeonOpticApp()
    app.run()