import os
import sys

from dotenv import load_dotenv
from transcriber import Transcriber
from diarizer import Diarizer
from merger import TranscriptMerger

load_dotenv()


def ensure_dir_exists(path):
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("python src/main.py audio/file.mp3 [output/transcript.txt]")
        return

    audio_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    if output_file is None:
        base_name = os.path.splitext(os.path.basename(audio_file))[0]
        output_file = os.path.join("output", f"{base_name}.txt")

    ensure_dir_exists(output_file)

    transcriber = Transcriber()
    diarizer = Diarizer()
    merger = TranscriptMerger()

    print("Transcribing...")
    transcript = transcriber.transcribe(audio_file)

    print("Detecting speakers...")
    speakers = diarizer.diarize(audio_file)

    print("Merging...")
    merged = merger.merge(transcript, speakers)

    with open(output_file, "w") as file:
        current_speaker = None

        for row in merged:
            if row["speaker"] != current_speaker:
                current_speaker = row["speaker"]
                file.write(f"\n[{current_speaker}]\n")

            file.write(row["text"] + "\n")

    print(f"Saved: {output_file}")


if __name__ == "__main__":
    main()
