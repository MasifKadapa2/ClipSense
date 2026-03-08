from faster_whisper import WhisperModel

model = WhisperModel("base")

def transcribe_audio(audio_path: str):
    segments, info = model.transcribe(audio_path)
    transcript = ""

    for segment in segments:
        transcript += segment.text + " "

    return transcript