import unittest
from unittest.mock import patch
from types import SimpleNamespace
from speaking_loop.voice import transcribe

class VoiceSegmentsTests(unittest.TestCase):
    def test_segment_timing_and_no_pronunciation_claim(self):
        model=SimpleNamespace(transcribe=lambda *a,**k: (iter([SimpleNamespace(start=0.2,end=1.1,text=" Hello "),SimpleNamespace(start=1.2,end=2.0,text=" world")]),SimpleNamespace(duration=2.5)))
        with patch("speaking_loop.voice.model",return_value=model):
            result=transcribe(b"mock audio","en")
        self.assertEqual(result["transcript"],"Hello world")
        self.assertEqual(result["segments"][0],{"start":0.2,"end":1.1,"text":"Hello"})
        self.assertEqual(result["duration_seconds"],2.5)
        self.assertIsNone(result["pronunciation_score"])

        self.assertEqual(result["timing"]["recognized_span_seconds"],1.7)
        self.assertEqual(result["timing"]["inter_segment_gaps_seconds"],[0.1])
