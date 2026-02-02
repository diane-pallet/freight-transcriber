"""Custom Textual widgets for the freight transcriber TUI."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Static

from freight_transcriber.config import settings


class TranscriptLine(Static):
    """A single timestamped transcript line."""
    pass


class TranscriptPane(VerticalScroll):
    """Scrolling pane showing live transcript lines."""

    line_count: reactive[int] = reactive(0)

    def compose(self) -> ComposeResult:
        yield Static("Live Transcript", classes="pane-title")

    def add_line(self, timestamp: str, text: str) -> None:
        label = Static(f"[dim]{timestamp}[/dim] {text}", markup=True)
        self.mount(label)
        self.line_count += 1
        # Trim old lines
        children = self.query(Static)
        # Keep the title + max lines
        while len(children) > settings.max_transcript_lines + 1:
            children[1].remove()
            children = self.query(Static)
        self.scroll_end(animate=False)

    def clear_transcript(self) -> None:
        for child in list(self.query(Static)):
            if "pane-title" not in child.classes:
                child.remove()
        self.line_count = 0


class ExplanationEntry(Static):
    """A single term explanation entry."""
    pass


class ExplanationPane(VerticalScroll):
    """Scrolling pane showing freight term explanations."""

    def compose(self) -> ComposeResult:
        yield Static("Term Explanations", classes="pane-title")

    def add_explanation(self, term: str, explanation: str) -> None:
        block = Static(
            f"[bold yellow]{term}[/bold yellow]\n{explanation}\n",
            markup=True,
        )
        self.mount(block)
        self.scroll_end(animate=False)

    def clear_explanations(self) -> None:
        for child in list(self.query(Static)):
            if "pane-title" not in child.classes:
                child.remove()


class StatusBar(Static):
    """Bottom status bar with recording state and stats."""

    recording: reactive[bool] = reactive(True)
    paused: reactive[bool] = reactive(False)
    term_count: reactive[int] = reactive(0)
    chunk_count: reactive[int] = reactive(0)
    model_name: reactive[str] = reactive("small")

    def render(self) -> str:
        if self.paused:
            state = "[bold red]Paused[/bold red]"
        elif self.recording:
            state = "[bold green]Recording[/bold green]"
        else:
            state = "[dim]Stopped[/dim]"
        return (
            f" {state}  model:{self.model_name}  "
            f"terms:#{self.term_count}  chunks:#{self.chunk_count}  │  "
            f"[dim]Q[/dim]:Quit  [dim]P[/dim]:Pause  [dim]C[/dim]:Clear"
        )

    def watch_paused(self) -> None:
        self.refresh()

    def watch_recording(self) -> None:
        self.refresh()

    def watch_term_count(self) -> None:
        self.refresh()

    def watch_chunk_count(self) -> None:
        self.refresh()


class HeaderBar(Static):
    """Top header bar."""

    def render(self) -> str:
        return " Freight Transcriber"
