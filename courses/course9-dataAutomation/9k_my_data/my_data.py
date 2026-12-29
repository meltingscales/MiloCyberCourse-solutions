"""9k: analyze YOUR OWN data. Companies keep a lot about you; the law lets you download it.

The grader runs on `sample_streaming_history.json` (made-up artists), which has the exact shape of
Spotify's "Extended streaming history" export. The bonus is running it on your real data:

  1. Spotify -> Account -> Privacy settings -> "Download your data" -> tick "Extended streaming history".
     It takes a few days to arrive by email. Unzip it into a folder named `my_spotify_data/` next to this file.
  2. python my_data.py my_spotify_data
     load_history() also accepts a folder: it reads every Streaming_History_Audio_*.json in it.

PRIVACY: never commit your real export. It's your listening history, IP addresses and more.
`my_spotify_data/` is already in .gitignore so `git add .` won't pick it up. Check with `git status` anyway.
(Same idea works for Google Takeout -> YouTube history, or Discord -> Privacy -> Request all of my data.)

Each play in the JSON list looks like:
    {"ts": "2026-09-01T07:04:00Z", "ms_played": 201345,
     "master_metadata_track_name": "Stack Trace", "master_metadata_album_artist_name": "Kernel Panic", ...}
Podcast episodes have None for the track and artist: skip those.

Expected output of `python my_data.py`:
    900 plays, 39.9 hours of music
    top artists:
      The Null Pointers      651.6 min
      Lo-Fi Lattice          596.6 min
      Kernel Panic           518.3 min
      DJ Bitshift            396.9 min
      Mx. Firewall           184.6 min
    most skipped: Rainy Terminal (26), Dangling Heart (22), Study Beats 2 (20)
    you listen most around 07:00 UTC
      00
      01
      02
      03
      04
      05
      06
      07 ########################################
      08 #######################
      09 ########################
      10 ###########
      11 #########
      12 ##########
      13 ####
      14 ###
      15 ###
      16 ##
      17 #############
      18 ##############
      19 ############
      20 ###############
      21 ##########
      22 #########
      23 #####
"""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
SKIP_MS = 30_000  # played less than 30 seconds = skipped


def load_history(path: Path) -> list[dict]:
    """Load the plays from a .json file, or from every Streaming_History_Audio_*.json in a folder (sorted by name).

    Return them as one list, dropping entries whose "master_metadata_track_name" is None (podcasts).
    Hint: Path(path).is_dir(), sorted(Path(path).glob("Streaming_History_Audio_*.json")), json.load(f)
    """
    path = Path(path)
    files = sorted(path.glob("Streaming_History_Audio_*.json")) if path.is_dir() else [path]
    plays = []
    for file in files:
        with open(file, encoding="utf-8") as f:
            plays.extend(p for p in json.load(f) if p.get("master_metadata_track_name") is not None)
    return plays


def top_artists(plays: list[dict], n: int = 5) -> list[tuple[str, float]]:
    """[(artist, minutes), ...] by total listening time (ms_played summed, / 60000, rounded to 1 decimal),
    most first, ties alphabetical. Rank by the rounded minutes."""
    ms = Counter()
    for p in plays:
        ms[p["master_metadata_album_artist_name"]] += p["ms_played"]
    minutes = [(artist, round(total / 60000, 1)) for artist, total in ms.items()]
    return sorted(minutes, key=lambda pair: (-pair[1], pair[0]))[:n]


def most_skipped(plays: list[dict], n: int = 3) -> list[tuple[str, int]]:
    """[(track, times skipped), ...]: plays shorter than SKIP_MS, counted by track name, most first, ties alphabetical."""
    counts = Counter(p["master_metadata_track_name"] for p in plays if p["ms_played"] < SKIP_MS)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def minutes_by_hour(plays: list[dict]) -> list[float]:
    """24 numbers: element h = minutes listened during hour h of the day (UTC), rounded to 1 decimal.

    The hour of a play: datetime.strptime(play["ts"], "%Y-%m-%dT%H:%M:%SZ").hour
    """
    ms = [0] * 24
    for p in plays:
        ms[datetime.strptime(p["ts"], "%Y-%m-%dT%H:%M:%SZ").hour] += p["ms_played"]
    return [round(m / 60000, 1) for m in ms]


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sample_streaming_history.json"
    plays = load_history(path)
    total = sum(p["ms_played"] for p in plays) / 3_600_000
    print(f"{len(plays)} plays, {total:.1f} hours of music")
    print("top artists:")
    for artist, minutes in top_artists(plays):
        print(f"  {artist:20} {minutes:7.1f} min")
    print("most skipped:", ", ".join(f"{t} ({n})" for t, n in most_skipped(plays)))
    hours = minutes_by_hour(plays)
    best = hours.index(max(hours))
    print(f"you listen most around {best:02d}:00 UTC")
    width = max(hours) / 40 or 1
    for h in range(24):
        print(f"  {h:02d} {'#' * round(hours[h] / width)}".rstrip())


if __name__ == "__main__":
    main()
