"""
Example custom skill: Urdu Audio Transcription
Drop this in /skills/ to enable voice-to-text for Urdu audio files.
Requires: pip install openai-whisper torch

Usage in chat: "transcribe [path-to-audio]"
"""

import os
from src.skills.engine import BaseSkill


class UrduTranscriptionSkill(BaseSkill):
    name = "urdu_transcribe"
    description = "Transcribes Urdu audio files using Whisper"
    triggers = ["transcribe", "urdu audio", "transcribe file"]

    def __init__(self):
        self._model = None

    def _load(self):
        if self._model is None:
            import whisper
            device = "cuda" if self._has_cuda() else "cpu"
            self._model = whisper.load_model("medium", device=device)

    def _has_cuda(self) -> bool:
        try:
            import torch
            return torch.cuda.is_available()
        except ImportError:
            return False

    def run(self, input: str) -> str:
        # Extract file path from message
        words = input.split()
        path = None
        for word in words:
            if os.path.exists(word):
                path = word
                break

        if not path:
            return "Please provide a valid audio file path. Example: transcribe C:\\audio\\lecture.mp3"

        try:
            self._load()
            result = self._model.transcribe(path, language="ur")
            text = result.get("text", "").strip()
            return f"Transcription:\n{text}" if text else "Could not transcribe audio."
        except Exception as e:
            return f"Transcription error: {e}"
