# NicheRadar

A YouTube research tool that finds videos performing unusually well **relative to their own channel**, then looks for topics where that happens across several independent creators.

> **Status:** early development (Milestone 0). Nothing below "Planned" exists yet.

## Run it

```powershell
git clone <your-repo-url>
cd nicheradar
python -m venv .venv
.venv\Scripts\Activate.ps1
python main.py
```

## Current features

- Loads sample video records from `samples/videos.json` and prints them.

## Planned

- Fetch public video stats from the YouTube Data API
- Store timestamped snapshots in SQLite
- Channel-relative outlier scores (views ÷ channel median)
- Topic grouping across distinct creators

All data in `samples/` is fictional.
