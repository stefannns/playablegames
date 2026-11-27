# Playable Lab

The finalized Italian playable library: **99 games** with editable source, compiled runtimes, current 3:4 covers, individual downloads and batch archives.

| Batch | Games |
|---|---:|
| Batch 1 | 38 |
| Batch 2 | 25 |
| Batch 3 | 36 |

Batch 3 uses the flick version **125b** in place of 125. Game 104 includes the recorded Christmas soundtrack and its attribution; fireplace audio is removed. The FYP player includes the latest adaptive cover gradients and Italian-only catalogue.

## Run locally

Python 3 is sufficient; no build or package installation is needed:

```sh
python3 serve.py
```

Open http://localhost:8000/ to use the review library and its FYP player. The three batches, covers, game downloads and batch downloads are served from this repository.

## Files

- `finished-games.json`: the 99-game inventory, batch membership and source/build/cover/archive hashes.
- `review/templates/it/<game>/`: editable packages, including `App.jsx`, async `check.js`, schema-1 `asset_manifest.json`, `cover.png` and `dist/`.
- `review/downloads/`: individual Italian ZIPs and three batch ZIPs. Batch 3 uses short Italian ZIP names without number prefixes.
- `review/covers/batch3/`: the latest 36 covers, overview and Italian-to-English name mapping.
- `fyp/public/resource/playable-batch/<task>/`: the same compiled games used by the FYP player.
- `fyp/`: editable FYP player source.
- `fyp-build/`: its checked-in static build.

The active catalogue contains only the finalized games above. Older unlisted resources retained from the original repository are not part of the finished deliveries.

## Verify the finished packages

```sh
python3 scripts/verify-finished-games.py
```

This checks ZIP contents, editable templates, runtime assets, covers, registry revisions and batch archives against the same inventory. Local verification does not establish acceptance by the native phone importer.

## Rebuild the FYP player

After installing the dependencies in `fyp/` (some upstream packages require ByteDance registry access):

```sh
cd fyp
npm run build:fyp
```

The build keeps `/resource/` local and writes `fyp-build/`. Game resources stay in `fyp/public/resource/`; they are not duplicated into the player build.

`vercel.json` supplies the URL mappings for static hosting. Deploying this repository remains separate from pushing to GitHub.
