from pytube import YouTube

def extract_video_id(url: str):
    yt = YouTube(url)
    return yt.video_id