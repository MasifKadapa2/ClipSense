from transcript_service.transcript_pipeline import get_video_transcript

url = input("Paste YouTube URL: ")

transcript = get_video_transcript(url)

print("\nTranscript Preview:\n")
print(transcript)