import io,wave,struct,unittest
from speaking_loop.timing import timing
class TimingTests(unittest.TestCase):
    def test_activity(self):
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setnchannels(1);w.setsampwidth(2);w.setframerate(16000)
            w.writeframes(struct.pack("<32000h",*([0]*16000+[1000,-1000]*8000)))
        x=timing(b.getvalue())
        self.assertAlmostEqual(x["active_seconds"],1)
        self.assertAlmostEqual(x["quiet_seconds"],1)
        self.assertEqual(x["scope"],"fixed_energy_threshold_not_speech_detection")
