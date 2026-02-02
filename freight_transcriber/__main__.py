"""CLI entry point for freight-transcriber."""

from __future__ import annotations

import argparse
import logging
import sys


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Live freight term transcription agent"
    )
    parser.add_argument(
        "--list-devices",
        action="store_true",
        help="List available audio input devices and exit",
    )
    parser.add_argument(
        "--device",
        type=str,
        default=None,
        help="Audio device name (default: auto-detect BlackHole)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Whisper model name (default: mlx-community/whisper-small-mlx)",
    )
    parser.add_argument(
        "--log-level",
        type=str,
        default="WARNING",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging level",
    )
    parser.add_argument(
        "--log-transcript",
        action="store_true",
        help="Log full transcript to file",
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s %(name)s %(levelname)s: %(message)s",
        filename="freight_transcriber.log" if args.log_level != "WARNING" else None,
    )

    if args.list_devices:
        from freight_transcriber.audio.devices import print_devices

        print("Available audio input devices:")
        print_devices()
        sys.exit(0)

    # Apply CLI overrides to settings
    from freight_transcriber.config import settings

    if args.device:
        settings.audio_device = args.device
    if args.model:
        settings.whisper_model = args.model
    if args.log_transcript:
        settings.log_transcript = True

    # Validate API key
    if not settings.anthropic_api_key:
        print(
            "Error: ANTHROPIC_API_KEY (or FT_ANTHROPIC_API_KEY) environment variable not set.\n"
            "Set it with: export ANTHROPIC_API_KEY=sk-ant-...",
            file=sys.stderr,
        )
        sys.exit(1)

    from freight_transcriber.app import FreightTranscriberApp

    app = FreightTranscriberApp()
    app.run()


if __name__ == "__main__":
    main()
