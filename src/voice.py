import time


class VoiceAlert:
    """Audio alert module: WAV playback via PyAudio, PWM buzzer fallback"""

    def __init__(self, wav_path=None, pwm_pin=42):
        self.wav_path = wav_path
        self.pwm_pin = pwm_pin

    def play_wav(self, path=None):
        """Play WAV file via K230 PyAudio API, fallback to buzzer beep"""
        path = path or self.wav_path
        if not path:
            self.beep()
            return
        try:
            from media.pyaudio import PyAudio
            import media.wave as wave
            from ybUtils.YbSpeaker import YbSpeaker
            from media.media import MediaManager
            spk = YbSpeaker()
            spk.enable()
            wf = wave.open(path, "rb")
            chunk = int(wf.get_framerate() / 25)
            p = PyAudio()
            p.initialize(chunk)
            MediaManager.init()
            stream = p.open(
                format=p.get_format_from_width(wf.get_sampwidth()),
                channels=wf.get_channels(),
                rate=wf.get_framerate(),
                output=True,
                frames_per_buffer=chunk)
            stream.volume(vol=75)
            data = wf.read_frames(chunk)
            while data:
                stream.write(data)
                data = wf.read_frames(chunk)
            stream.stop_stream()
            stream.close()
            p.terminate()
            wf.close()
            spk.disable()
            MediaManager.deinit()
        except Exception:
            self.beep()

    def beep(self, duration=300):
        """PWM buzzer beep, fallback to print"""
        try:
            from machine import PWM
            buzzer = PWM(self.pwm_pin, freq=2000, duty=50)
            time.sleep_ms(duration)
            buzzer.deinit()
        except Exception:
            print("[ALERT] beep")

    def announce(self):
        """Alert pattern: three short + one long beep, exception isolated"""
        for _ in range(3):
            try:
                self.beep(200)
            except Exception:
                pass
            time.sleep_ms(100)
        try:
            self.beep(400)
        except Exception:
            pass
