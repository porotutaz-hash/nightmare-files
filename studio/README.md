# Bolt vs Brick studio
- `engine.py`: characters (bolt, brick, egg), props, captions, sound, renderer. Do not change the look of the characters.
- `tts.py NAME`: narrates `NAME.json` with Kokoro, writes `NAME_voice.wav` and `NAME_t.json`.
- `ep01.py t` draws a preview sheet, `ep01.py r` renders. Use it as the example for a new episode, with new scenes.
- Kokoro files (`kokoro-v1.0.onnx`, `voices-v1.0.bin`) go next to the scripts and are not committed.
