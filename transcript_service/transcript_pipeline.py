from .video_utils import extract_video_id
from .youtube_transcript import get_youtube_transcript
from .audio_downloader import download_audio
from .transcriber import transcribe_audio


def get_video_transcript(url: str):
    video_id = extract_video_id(url)

    print("Trying YouTube transcript...")

    transcript = get_youtube_transcript(video_id)

    if transcript:
        print("Transcript found via YouTube API")
        return transcript

    print("No subtitles found. Using Whisper...")

    audio_path = download_audio(url)

    transcript = transcribe_audio(audio_path)

    return transcript