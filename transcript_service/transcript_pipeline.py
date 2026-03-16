from .video_utils import extract_video_id
from .youtube_transcript import get_youtube_transcript
from .audio_downloader import get_audio_url
from .transcriber import transcribe_audio


def get_video_transcript(url: str):
    video_id = extract_video_id(url)

    print("Trying YouTube transcript...")

    transcript = get_youtube_transcript(video_id)

    if transcript:
        print("Transcript found via YouTube API")
        return transcript

    print("No subtitles found. Using Whisper (streaming audio)...")

    audio_url = get_audio_url(url)
    if not audio_url:
        print("Could not resolve audio stream URL.")
        return None

    transcript = transcribe_audio(audio_url)

    return transcript
