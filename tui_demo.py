from textual.app import App, ComposeResult
from textual.widgets import Button, Header, Static, Footer

class MainApp(App):
    TITLE = "Raw Text to ML Data"
    BINDINGS = [("q", "quit", "exit")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Button("HI", id="bttn")
        yield Footer()
        yield Static("THIS IS A DEMO")

    def bttn_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "bttn":
            self.query_one("#Greet", Static).update("Pressed!")


if __name__ == "__main__":
    MainApp().run()
