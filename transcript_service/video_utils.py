# from urllib.parse import urlparse, parse_qs

# def extract_video_id(url: str):
#     parsed = urlparse(url)

#     if parsed.hostname == "youtu.be":
#         return parsed.path[1:]

#     if parsed.hostname in ["www.youtube.com", "youtube.com"]:
#         return parse_qs(parsed.query)["v"][0]

#     raise ValueError("Invalid YouTube URL")


from pytube import YouTube

def extract_video_id(url: str):
    yt = YouTube(url)
    return yt.video_id