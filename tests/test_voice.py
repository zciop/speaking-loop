import unittest
from speaking_loop.voice import transcribe, LANGUAGE_CODES, MAX_BYTES
class VoiceTests(unittest.TestCase):
    def test_invalid_inputs(self):
        for audio,target in [(b"", "ja"),(b"x","invalid"),(b"x"*(MAX_BYTES+1),"ko")]:
            with self.assertRaises(ValueError):
                transcribe(audio,target)
    def test_mandarin_mapping(self):
        self.assertEqual(LANGUAGE_CODES["zh-Hans"],LANGUAGE_CODES["zh-Hant"])
