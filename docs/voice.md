# Local voice preview
Install: pip install -e '.[test,voice]'
Set SPEAKING_LOOP_VOICE=local and start the API on loopback.
First recognition may download Whisper small weights. Browser speech synthesis uses device/browser voices; availability and offline behavior vary.
Audio is temporarily stored for decoding and removed on exit. Do not deploy publicly: authentication and resource controls are incomplete.
Transcription does not establish pronunciation, stress, pitch accent or tone accuracy. Those require separate validated acoustic measurements.
