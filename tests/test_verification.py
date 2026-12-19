"""Tests for the scientific verification module."""

import os
import sys
import unittest
from unittest.mock import patch

import numpy as np

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

import SourceCode as sc
import verification


def _cfg(left=432.0, right=440.0, beat_type="binaural"):
    return sc.AudioConfig(
        sample_rate=44100, left_volume=0.8, right_volume=0.8,
        left_waveform="Sine", right_waveform="Sine",
        noise_type="None", noise_volume=0.0, use_ramp=False,
        left_frequency=left, right_frequency=right, carrier_hz=0.0,
        start_beat_hz=0.0, end_beat_hz=0.0, ramp_duration_s=0.0,
        beat_type=beat_type,
    )


def _render(seconds=1.0, **kwargs):
    cfg = _cfg(**kwargs)
    return cfg, sc.BinauralGenerator(cfg).generate_block(int(seconds * cfg.sample_rate))


class TestValidateSignal(unittest.TestCase):
    def test_accepts_exact_tone(self):
        _, audio = _render()
        self.assertEqual(verification.validate_signal(audio, 44100, 432.0, 440.0, 1.0), [])

    def test_detects_detuned_tone(self):
        _, audio = _render()
        errors = verification.validate_signal(audio, 44100, 433.0, 440.0, 1.0)
        self.assertTrue(any("Left Frequency Mismatch" in e for e in errors))

    def test_detects_dc_offset(self):
        _, audio = _render()
        audio[:, 0] += 0.02
        errors = verification.validate_signal(audio, 44100, 432.0, 440.0, 1.0)
        self.assertTrue(any("DC Offset" in e for e in errors))

    def test_detects_clipping(self):
        _, audio = _render()
        audio = np.clip(audio * 3.0, -2.0, 2.0)
        errors = verification.validate_signal(audio, 44100, 432.0, 440.0, 1.0)
        self.assertTrue(any("Clipping" in e for e in errors))

    def test_silence_is_an_error(self):
        errors = verification.validate_signal(np.zeros((44100, 2)), 44100, 432.0, 440.0, 1.0)
        self.assertTrue(any("silent" in e for e in errors))


class TestValidateExport(unittest.TestCase):
    def _drain_export_events(self):
        while True:
            try:
                sc.export_events.get_nowait()
            except sc.queue.Empty:
                break

    def test_validate_export_uses_real_streaming_path(self):
        try:
            errors = verification.validate_export(sc.BinauralGenerator, _cfg(), 1.0)
        finally:
            self._drain_export_events()
        self.assertEqual(errors, [])

    def test_writer_regression_is_caught(self):
        original_write = sc._StreamingWavWriter.write

        def corrupt_write(writer, block):
            original_write(writer, np.zeros_like(block))

        try:
            with patch.object(sc._StreamingWavWriter, "write", corrupt_write):
                errors = verification.validate_export(sc.BinauralGenerator, _cfg(), 1.0)
        finally:
            self._drain_export_events()
        self.assertTrue(any("Content Mismatch" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
