_ThisAudioSegment = None

class AudioSegment:
    """
    Minimal shim for tests to avoid heavy pydub/audioop dependency.
    Provides from_file, silent, slicing, len, and export methods used in code/tests.
    """
    def __init__(self, length_ms: int = 0):
        self._len = int(length_ms)

    def __len__(self):
        return self._len

    def __getitem__(self, sl):
        start = sl.start or 0
        stop = sl.stop if sl.stop is not None else self._len
        return AudioSegment(max(0, int(stop - start)))

    @staticmethod
    def from_file(path: str):
        # Return a dummy 1.5s audio segment
        return _ThisAudioSegment(1500)

    @staticmethod
    def silent(duration: int):
        return _ThisAudioSegment(duration)

    def export(self, buf, format: str = "mp3"):
        # Support both file-like objects and path strings
        data = b"\x00" * 10
        if hasattr(buf, "write"):
            buf.write(data)
        else:
            with open(buf, "wb") as f:
                f.write(data)

# Keep a stable reference to constructor even if pydub.AudioSegment is monkeypatched later
_ThisAudioSegment = AudioSegment

