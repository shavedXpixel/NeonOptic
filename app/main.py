from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Header, Footer, Static

class DashboardPanel(Static):
    """A generic panel widget for our dashboard."""
    def compose(self) -> ComposeResult:
        # yield a title (Static widget) based on the ID we pass
        title_text = f"// {self.id.upper()} //"
        yield Static(title_text, classes="panel-title")
        yield Static("INITIALIZING SYSTEM...", id=f"content-{self.id}")

class NeonOpticApp(App):
    """The main application class."""
    
    # Link the CSS file
    CSS_PATH = "layout.tcss"
    
    # Keyboard bindings (we will add more later)
    BINDINGS = [
        ("q", "quit", "Quit System"),
    ]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header(show_clock=True)
        
        # The Grid Container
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