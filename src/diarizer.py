import os

from pyannote.audio import Pipeline


class Diarizer:
    def __init__(self):
        self.pipeline = Pipeline.from_pretrained(
            "pyannote/speaker-diarization-community-1",
            token=os.getenv("HF_TOKEN")
        )

    def diarize(self, audio_path):
        diarization = self.pipeline(audio_path)

        if hasattr(diarization, "speaker_diarization"):
            annotation = diarization.speaker_diarization
        else:
            annotation = diarization

        results = []

        for turn, _, speaker in annotation.itertracks(yield_label=True):
            results.append({
                "start": turn.start,
                "end": turn.end,
                "speaker": speaker
            })

        return results
