"""Textual TUI application for the freight transcriber."""

from __future__ import annotations

import logging

from textual.app import App, ComposeResult
from textual.containers import Horizontal

from freight_transcriber.pipeline import Pipeline
from freight_transcriber.ui.widgets import (
    ExplanationPane,
    HeaderBar,
    StatusBar,
    TranscriptPane,
)

log = logging.getLogger(__name__)


class FreightTranscriberApp(App):
    """Main TUI application."""

    CSS_PATH = "ui/styles.tcss"
    TITLE = "Freight Transcriber"

    BINDINGS = [
        ("q", "quit_app", "Quit"),
        ("p", "toggle_pause", "Pause/Resume"),
        ("c", "clear_all", "Clear"),
    ]

    def __init__(self) -> None:
        super().__init__()
        self.pipeline: Pipeline | None = None
        self._transcript_pane: TranscriptPane | None = None
        self._explanation_pane: ExplanationPane | None = None
        self._status_bar: StatusBar | None = None

    def compose(self) -> ComposeResult:
        yield HeaderBar(id="header")
        with Horizontal(id="main"):
            yield TranscriptPane(id="transcript-pane")
            yield ExplanationPane(id="explanation-pane")
        yield StatusBar(id="footer")

    async def on_mount(self) -> None:
        self._transcript_pane = self.query_one("#transcript-pane", TranscriptPane)
        self._explanation_pane = self.query_one("#explanation-pane", ExplanationPane)
        self._status_bar = self.query_one("#footer", StatusBar)

        # Extract model short name for status bar
        from freight_transcriber.config import settings

        model_short = settings.whisper_model.rsplit("/", 1)[-1].replace("whisper-", "").replace("-mlx", "")
        self._status_bar.model_name = model_short

        # Start pipeline
        self.pipeline = Pipeline(self)
        try:
            await self.pipeline.start()
        except Exception as e:
            log.exception("Failed to start pipeline")
            self.notify(f"Pipeline error: {e}", severity="error", timeout=10)

    def call_from_thread_safe(self, callback, *args) -> None:
        """Schedule a callback on the main thread via call_from_thread or post_message."""
        self.call_later(callback, *args)

    def on_transcript_line(self, timestamp: str, text: str, chunk_count: int) -> None:
        if self._transcript_pane:
            self._transcript_pane.add_line(timestamp, text)
        if self._status_bar:
            self._status_bar.chunk_count = chunk_count

    def on_explanation(self, term: str, explanation: str) -> None:
        if self._explanation_pane:
            self._explanation_pane.add_explanation(term, explanation)
        if self._status_bar:
            self._status_bar.term_count += 1

    async def action_quit_app(self) -> None:
        if self.pipeline:
            await self.pipeline.stop()
        self.exit()

    async def action_toggle_pause(self) -> None:
        if self.pipeline:
            if self.pipeline.paused:
                self.pipeline.resume()
            else:
                self.pipeline.pause()
            if self._status_bar:
                self._status_bar.paused = self.pipeline.paused

    def action_clear_all(self) -> None:
        if self._transcript_pane:
            self._transcript_pane.clear_transcript()
        if self._explanation_pane:
            self._explanation_pane.clear_explanations()
        if self.pipeline:
            self.pipeline.detector.reset()
            self.pipeline.explainer.reset()
        if self._status_bar:
            self._status_bar.term_count = 0
            self._status_bar.chunk_count = 0
