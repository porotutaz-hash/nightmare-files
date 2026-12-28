# Bolt vs Brick studio
- `engine.py`: characters (bolt, brick, egg), props, captions, sound, renderer. Do not change the look of the characters.
- `vs_decode.py RESULT.txt OUT.wav`: saves a VoiceStudio result as WAV. `assemble.py NAME`: joins `voix/NAME_*.wav` into `NAME_voice.wav` and `NAME_t.json`.
- `ep06.py t` draws a preview sheet, `ep06.py r` renders. Latest example for a new episode, with new scenes.
- Voice takes are not committed, so older episodes need their lines generated again before a new render.
- `ep01` only: `tts.py` with Kokoro (`kokoro-v1.0.onnx`, `voices-v1.0.bin`), not committed.
