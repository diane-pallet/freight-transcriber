"""Audio device enumeration and BlackHole auto-detection."""

from __future__ import annotations

import sounddevice as sd


def list_audio_devices() -> list[dict]:
    """Return all available audio input devices."""
    devices = sd.query_devices()
    inputs = []
    for i, dev in enumerate(devices):
        if dev["max_input_channels"] > 0:
            inputs.append({"index": i, **dev})
    return inputs


def find_blackhole_device() -> dict | None:
    """Auto-detect a BlackHole virtual audio device."""
    for dev in list_audio_devices():
        if "blackhole" in dev["name"].lower():
            return dev
    return None


def get_device_index(name: str | None) -> int:
    """Resolve a device name (or None for auto-detect) to a device index."""
    if name is None:
        dev = find_blackhole_device()
        if dev is None:
            raise RuntimeError(
                "BlackHole audio device not found. "
                "Install it with: brew install blackhole-2ch\n"
                "Then create a Multi-Output Device in Audio MIDI Setup."
            )
        return dev["index"]

    devices = list_audio_devices()
    for dev in devices:
        if name.lower() in dev["name"].lower():
            return dev["index"]
    raise RuntimeError(f"Audio device matching '{name}' not found.")


def print_devices() -> None:
    """Print available input devices for CLI --list-devices."""
    devices = list_audio_devices()
    if not devices:
        print("No input devices found.")
        return
    blackhole = find_blackhole_device()
    for dev in devices:
        marker = " <-- BlackHole" if blackhole and dev["index"] == blackhole["index"] else ""
        print(
            f"  [{dev['index']}] {dev['name']}  "
            f"(ch={dev['max_input_channels']}, sr={dev['default_samplerate']:.0f})"
            f"{marker}"
        )
