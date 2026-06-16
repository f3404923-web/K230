import time

class VoiceAlert:
    def __init__(self, wav_path=None, pwm_pin=22):
        self.wav_path = wav_path
        self.pwm_pin = pwm_pin
        self._player = None

        # Try audio module (CANMV K230)
        try:
            import audio
            self._player = audio.Audio()
            self._player.volume(80)
        except ImportError:
            self._player = None

    def play_wav(self, path=None):
        path = path or self.wav_path
        if self._player and path:
            try:
                self._player.play(path)
                return
            except Exception:
                pass
        # fallback: beep
        self.beep()

    def beep(self, duration=300):
        if self._player:
            try:
                self._player.play_tone(2000, duration)
                return
            except Exception:
                pass
        # PWM buzzer fallback
        try:
            from machine import Pin, PWM
            buzzer = PWM(Pin(self.pwm_pin), freq=2000, duty=512)
            time.sleep_ms(duration)
            buzzer.deinit()
        except Exception:
            print("[ALERT] beep")

    def announce(self):
        self.beep(200)
        time.sleep_ms(100)
        self.beep(200)
        time.sleep_ms(100)
        self.beep(400)
