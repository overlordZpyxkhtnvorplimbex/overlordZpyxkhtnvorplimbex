import sys, json

try:
    data = json.loads(sys.argv[1])
except Exception:
    data = {}

listens = data.get("payload", {}).get("listens", [])

track = ""
if listens:
    meta = listens[0].get("track_metadata", {})
    artist = meta.get("artist_name", "")
    title = meta.get("track_name", "")
    if artist and title:
        track = f"{artist} — {title}"

print(f"track={track}")
