"""Test the AudioEngine class from SourceCode.py."""

import unittest
from unittest.mock import patch, MagicMock
import os
import sys
import time

import numpy as np

# Add project root to path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Mock heavy dependencies before importing SourceCode to allow testing
# the AudioEngine's logic without requiring sounddevice (numpy and scipy
# stay real; UI/output mocks come from tests/conftest.py).
MOCK_MODULES = {
    'sounddevice': MagicMock(),
    'ttkbootstrap': MagicMock(),
}

for mod_name, mock_obj in MOCK_MODULES.items():
    if mod_name not in sys.modules:
        sys.modules[mod_name] = mock_obj

import SourceCode


class TestAudioEngine(unittest.TestCase):
    """Test the AudioEngine class."""

    @patch('SourceCode.sd')
    @patch('SourceCode.BinauralGenerator')
    def test_start_binaural(self, mock_binaural_gen, mock_sd):
        """Test starting the audio engine for binaural beats."""
        engine = SourceCode.AudioEngine()
        cfg = MagicMock(beat_type='binaural', sample_rate=44100)

        engine.start(cfg)

        mock_binaural_gen.assert_called_once_with(cfg)
        self.assertTrue(engine.is_playing)
        self.assertIsNotNone(engine.generator)
        mock_sd.OutputStream.assert_called_once()
        engine._stream.start.assert_called_once()

        # Cleanup
        engine.stop()

    @patch('SourceCode.sd')
    @patch('SourceCode.IsochronicGenerator')
    def test_start_isochronic(self, mock_isochronic_gen, mock_sd):
        """Test starting the audio engine for isochronic tones."""
        engine = SourceCode.AudioEngine()
        cfg = MagicMock(beat_type='isochronic', sample_rate=44100)

        engine.start(cfg)

        mock_isochronic_gen.assert_called_once_with(cfg)
        self.assertTrue(engine.is_playing)
        self.assertIsNotNone(engine.generator)
        mock_sd.OutputStream.assert_called_once()
        engine._stream.start.assert_called_once()

        # Cleanup
        engine.stop()

    @patch('SourceCode.sd')
    @patch('SourceCode.BinauralGenerator')
    def test_stop(self, mock_binaural_gen, mock_sd):
        """Test stopping the audio engine."""
        engine = SourceCode.AudioEngine()
        cfg = MagicMock(beat_type='binaural', sample_rate=44100)

        # Mock the generator instance
        mock_gen_instance = mock_binaural_gen.return_value
        mock_gen_instance.is_finished = False

        engine.start(cfg)
        self.assertTrue(engine.is_playing)
        stream = engine._stream

        engine.stop()

        mock_gen_instance.request_stop.assert_called_once()
        stream.stop.assert_called_once()
        stream.close.assert_called_once()
        self.assertFalse(engine.is_playing)
        self.assertIsNone(engine.generator)
        self.assertIsNone(engine.last_block)

    @patch('SourceCode.sd')
    def test_stop_when_not_playing(self, mock_sd):
        """Test that stop() does nothing if not playing."""
        engine = SourceCode.AudioEngine()
        self.assertFalse(engine.is_playing)

        engine.stop()

        mock_sd.OutputStream.assert_not_called()

    @patch('SourceCode.sd')
    @patch('SourceCode.logger')
    def test_start_exception(self, mock_logger, mock_sd):
        """Test exception handling during start."""
        mock_sd.OutputStream.side_effect = Exception("Device error")

        engine = SourceCode.AudioEngine()
        cfg = MagicMock(beat_type='binaural', sample_rate=44100)

        with self.assertRaises(Exception):
            engine.start(cfg)

        self.assertFalse(engine.is_playing)
        mock_logger.error.assert_called_with("Failed to start audio", exc_info=True)

    @patch('SourceCode.sd')
    @patch('SourceCode.BinauralGenerator')
    def test_callback_stop_propagates(self, mock_binaural_gen, mock_sd):
        """A finished generator must raise CallbackStop out of the callback."""
        class CallbackStop(Exception):
            pass

        mock_sd.CallbackStop = CallbackStop
        gen = mock_binaural_gen.return_value
        gen.is_finished = True
        gen.generate_block.return_value = np.zeros((256, 2), dtype=np.float32)

        engine = SourceCode.AudioEngine()
        self.addCleanup(engine.stop)
        cfg = MagicMock(beat_type='binaural', sample_rate=44100)
        engine.start(cfg)

        callback = mock_sd.OutputStream.call_args.kwargs['callback']
        outdata = np.zeros((256, 2), dtype=np.float32)
        with self.assertRaises(CallbackStop):
            callback(outdata, 256, None, None)

    @patch('SourceCode.sd')
    @patch('SourceCode.BinauralGenerator')
    def test_callback_writes_block_and_last_block(self, mock_binaural_gen, mock_sd):
        """The callback must copy the generated block to outdata and the scope."""
        gen = mock_binaural_gen.return_value
        gen.is_finished = False
        gen.generate_block.return_value = np.ones((256, 2), dtype=np.float32)

        engine = SourceCode.AudioEngine()
        self.addCleanup(engine.stop)
        engine.start(MagicMock(beat_type='binaural', sample_rate=44100))

        callback = mock_sd.OutputStream.call_args.kwargs['callback']
        outdata = np.zeros((256, 2), dtype=np.float32)
        callback(outdata, 256, None, None)

        self.assertTrue(np.allclose(outdata, 1.0))
        self.assertTrue(np.allclose(engine.get_last_block(), 1.0))

    @patch('SourceCode.sd')
    @patch('SourceCode.BinauralGenerator')
    def test_callback_error_fills_silence(self, mock_binaural_gen, mock_sd):
        """An unexpected generator error must not leak a partial buffer."""
        class CallbackStop(Exception):
            pass

        mock_sd.CallbackStop = CallbackStop
        gen = mock_binaural_gen.return_value
        gen.is_finished = False
        gen.generate_block.side_effect = RuntimeError("boom")

        engine = SourceCode.AudioEngine()
        self.addCleanup(engine.stop)
        engine.start(MagicMock(beat_type='binaural', sample_rate=44100))

        callback = mock_sd.OutputStream.call_args.kwargs['callback']
        outdata = np.ones((256, 2), dtype=np.float32)
        callback(outdata, 256, None, None)

        self.assertFalse(np.any(outdata))

    def test_get_elapsed_time(self):
        """Test elapsed time calculation."""
        engine = SourceCode.AudioEngine()
        self.assertEqual(engine.get_elapsed_time(), 0.0)

        engine.is_playing = True
        engine.start_time = time.time() - 5.0

        self.assertAlmostEqual(engine.get_elapsed_time(), 5.0, delta=0.1)

        # With an active generator, elapsed time follows the audio clock.
        engine.current_config = MagicMock(sample_rate=44100)
        engine.generator = MagicMock(samples_generated=22050)
        self.assertAlmostEqual(engine.get_elapsed_time(), 0.5)


if __name__ == '__main__':
    unittest.main()
