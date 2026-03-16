import yt_dlp

def get_audio_url(url: str) -> str | None:
    ydl_opts = {
        "format": "bestaudio/best",
        "noplaylist": True,
        "quiet": True,
        "skip_download": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    if not info:
        return None

    requested = info.get("requested_formats")
    if requested:
        for fmt in requested:
            if fmt.get("acodec") and fmt.get("acodec") != "none":
                return fmt.get("url")

    return info.get("url")
