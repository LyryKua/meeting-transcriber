class TranscriptMerger:

    def merge(self, transcript, speakers):

        merged = []

        for segment in transcript:

            midpoint = (
                segment["start"] +
                segment["end"]
            ) / 2

            speaker_name = "UNKNOWN"

            for speaker in speakers:
                if (
                    speaker["start"]
                    <= midpoint
                    <= speaker["end"]
                ):
                    speaker_name = speaker["speaker"]
                    break

            merged.append({
                "speaker": speaker_name,
                "text": segment["text"]
            })

        return merged
