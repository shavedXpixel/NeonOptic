import psutil
from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Header, Footer, Static, ProgressBar, DataTable
from textual.reactive import reactive

class DashboardPanel(Static):
    """A generic panel widget."""
    def compose(self) -> ComposeResult:
        title_text = f"// {self.id.upper()} //"
        yield Static(title_text, classes="panel-title")
        
        if self.id == "cpu":
            yield Static("CPU Load:", classes="label")
            yield ProgressBar(total=100, show_eta=False, id="bar-cpu")
            yield Static("0%", id="val-cpu")
            
        elif self.id == "memory":
            yield Static("RAM Usage:", classes="label")
            yield ProgressBar(total=100, show_eta=False, id="bar-memory")
            yield Static("0%", id="val-memory")
            
        elif self.id == "network":
            # Two static widgets for upload/download
            yield Static("⬇ DOWNLOAD: 0 KB/s", id="net-down", classes="net-stat")
            yield Static("⬆ UPLOAD:   0 KB/s", id="net-up", classes="net-stat")
            
        elif self.id == "processes":
            # A table to list processes
            yield DataTable(id="proc-table")

class NeonOpticApp(App):
    """The main application class."""
    
    CSS_PATH = "layout.tcss"
    BINDINGS = [("q", "quit", "Quit System")]

    def on_mount(self) -> None:
        """Called when app starts."""
        self.last_net = psutil.net_io_counters()
        
        table = self.query_one("#proc-table", DataTable)
        table.add_columns("PID", "NAME", "CPU%")
        table.cursor_type = "row"
        
        self.set_interval(1.0, self.update_stats)

    def update_stats(self) -> None:
        """Fetch system stats and update the UI."""
        
        # --- 1. CPU & Memory ---
        cpu_percent = psutil.cpu_percent(interval=None)
        mem = psutil.virtual_memory()
        
        try:
            # CPU Update
            bar_cpu = self.query_one("#bar-cpu", ProgressBar)
            bar_cpu.update(total=100, progress=cpu_percent)
            
            # CPU Color Logic
            if cpu_percent > 80:
                bar_cpu.styles.color = "red"
            elif cpu_percent > 50:
                bar_cpu.styles.color = "yellow"
            else:
                bar_cpu.styles.color = "green"

            self.query_one("#val-cpu", Static).update(f"{cpu_percent}%")
            
            # Memory Update
            self.query_one("#bar-memory", ProgressBar).update(total=100, progress=mem.percent)
            self.query_one("#val-memory", Static).update(f"{mem.percent}% ({mem.used // (1024*1024)} MB)")
        except Exception:
            pass

        # --- 2. Network Speed Calculation (FIXED) ---
        curr_net = psutil.net_io_counters()
        
        bytes_sent = curr_net.bytes_sent - self.last_net.bytes_sent
        bytes_recv = curr_net.bytes_recv - self.last_net.bytes_recv
        
        self.last_net = curr_net
        
        k_sent = bytes_sent / 1024  # Upload Speed
        k_recv = bytes_recv / 1024  # Download Speed
        
        try:
            # FIX: Use k_recv for DOWNLOAD and k_sent for UPLOAD
            self.query_one("#net-down", Static).update(f"⬇ DOWNLOAD: {k_recv:.1f} KB/s")
            self.query_one("#net-up", Static).update(f"⬆ UPLOAD:   {k_sent:.1f} KB/s")
        except Exception:
            pass

        # --- 3. Top Processes ---
        procs = []
        for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
            try:
                procs.append(p.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        top_procs = sorted(procs, key=lambda x: x['cpu_percent'], reverse=True)[:10]
        
        try:
            table = self.query_one("#proc-table", DataTable)
            table.clear()
            for p in top_procs:
                table.add_row(p['pid'], p['name'], f"{p['cpu_percent']}%")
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