# Pukey Goddess Shot Trick — macOS cutscene fix

[Русский](README.md)

Fixes black cutscenes in the Steam version of Pukey Goddess Shot Trick (App ID 4150720) on Apple Silicon with NotProton 1.2.9 and **CrossOver Preview 27.0.0.41073**. Pick the DLL for your runner. Both versions use the same [Engine.ini setting](Engine.ini).

| Runner | Patched DLL | Subfolder inside the runner |
| --- | --- | --- |
| **FEX** | [winegstreamer.dll (ARM64X)](bin/fex/winegstreamer.dll) | `aarch64-windows/` |
| Rosetta | [winegstreamer.dll (x86-64)](bin/winegstreamer.dll) | `x86_64-windows/` |

## Installation

1. Launch the game once with your chosen runner, then quit.
2. In Finder, press **⌘⇧G**, open the folder below, and navigate to the subfolder listed for your runner.

   ```text
   ~/Library/Application Support/notproton/launchers/4150720/runner/lib/wine/
   ```

3. Run `shasum -a 256 winegstreamer.dll` in that subfolder. If the hash matches the patched DLL, the fix is already installed. If it matches the stock DLL for your runner, back up the original as `winegstreamer.dll.original` and copy the patched DLL into its place. For any other hash, stop.
4. Open the game's configuration folder in Finder.

   ```text
   ~/Library/Application Support/Steam/steamapps/compatdata/4150720/pfx/drive_c/users/steamuser/AppData/Local/PUKEY_GODDESS_SHOT_TRICK/Saved/Config/Windows/
   ```

   If the prefix is in another Steam library, use that library's `steamapps` folder. Create `Engine.ini` or add `Electra.Win.H264UseOldOutputPath=1` under `[ConsoleVariables]` in the existing file. Add the section if it is missing.
5. Launch the game from Steam. To undo the fix, restore the original DLL and remove the added setting. If NotProton rebuilds the runner or prefix, you may need to apply the fix again.

## SHA-256 checksums

| Runner | Stock 41073 DLL | Patched DLL |
| --- | --- | --- |
| FEX | `13034832af120cfa0a6d775ea7b77a8777e4de548ac4a391470830e4e29ad75f` | `709ff0b9ef5820a71534c2c34dc5c16d492d753e6864098dc0e7f0c340e4e2b3` |
| Rosetta | `3e3111eff789e5c9aea2b84e896781aa73010c0ac85ad78da47ebfdc2a317fff` | `39c01ef5a5b2d8eda586b083e975a41d9a3631f9e184ff78ccb2ea4470736030` |

[patch.py](patch.py) identifies the runner from the stock DLL's hash and produces a byte-for-byte match for the bundled DLL. Choose a new file as the output path.

```sh
python3 patch.py /path/to/stock/winegstreamer.dll ./winegstreamer.dll
```

## Verification

The patch exposes NV12 for H.264, disables the decoder's Direct3D attributes, and removes extra alignment from the output frame planes. The Electra setting sends video frames through a buffer in system memory. See the [write-up of a similar fix for Atomic Heart](https://github.com/meschc/atomic-heart-crossover-white-screen-fix) and the [explanation of the Electra setting](https://macgamefix.app/games/mortal-shell-2).

- **FEX.** The game launched with the ARM64X DLL, and the decoder log confirmed 2560×1440 NV12 frame output. Visual verification in the game window is pending.
- **Rosetta.** The decoder log confirmed frame output, and in-game playback was verified visually.

## DLL provenance

The DLLs are Wine GStreamer components from CrossOver Preview 41073 (Wine 11.17) modified on December 8, 2026. Wine is licensed under the [LGPL 2.1 or later](COPYING.LIB). The corresponding CodeWeavers source archive is `crossover-sources-20261015.tar.gz`. The specific archive is available through the [CrossOver Preview downloads page](https://www.codeweavers.com/preview/download) or by contacting CodeWeavers. This repository is intended for personal use. Before publicly redistributing the binary, make the corresponding source code and modifications available to recipients.
