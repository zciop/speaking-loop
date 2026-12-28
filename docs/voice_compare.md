# Experimental reference comparison

POST /voice/compare with a binary body: four-byte unsigned big-endian reference WAV length, reference WAV bytes, then learner WAV bytes. Both must meet the existing mono PCM16 WAV constraints. The endpoint normalizes voiced pitch relative to each recording's median and interpolates to 20 points. This discards absolute pitch and unvoiced timing; it is not phoneme alignment, vowel duration, lexical tone classification or pronunciation grading. Use only matching utterances for exploratory comparison. Browser upload UI and real recordings remain to be tested.
