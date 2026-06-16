# Voice alert module
try:
    import audio
except ImportError:
    audio = None

class VoiceAlert:
    def __init__(self, wav_path=None):
        self.wav_path = wav_path
        self.player = None
        if audio:
            self.player = audio.Audio()

    def play(self, wav_path=None):
        path = wav_path or self.wav_path
        if not path:
            return
        if self.player:
            self.player.play(path)
        else:
            print("[VOICE]", path)

    def beep(self):
        # PWM buzzer fallback
        from machine import Pin, PWM
        try:
            buzzer = PWM(Pin(22), freq=2000, duty=50)
            import time
            time.sleep(0.3)
            buzzer.deinit()
        except:
            print("[VOICE] beep")
