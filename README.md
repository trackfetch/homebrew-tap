# homebrew-tap

Homebrew tap for [trackfetch](https://github.com/trackfetch/trackfetch).

## Install

```sh
brew install trackfetch/tap/trackfetch
```

`brew install` downloads prebuilt files: trackfetch itself is never compiled, and
on macOS neither is `ffmpeg`.

- **macOS** (Apple Silicon and Intel): the formula installs the prebuilt
  `trackfetch` binary, and `ffmpeg` and `ffprobe` come prebuilt inside the
  formula too, so neither is compiled — even on macOS versions and Intel Macs
  where Homebrew has no `ffmpeg` bottle. `yt-dlp` and `deno` are installed by
  Homebrew as usual.
- **Linux**: `trackfetch` comes prebuilt and `yt-dlp`, `ffmpeg` and `deno` are
  installed from Homebrew.

`pillow` is installed as a dependency so the Python image library used for
cover-art resizing is always present.

The default iTunes metadata source needs no API key. Spotify credentials are optional and only needed when you select Spotify; see [Spotify credentials](https://github.com/trackfetch/trackfetch#spotify-credentials).

## Update

```sh
brew upgrade trackfetch
```

This also refreshes the bundled `ffmpeg` and `ffprobe`. New releases land here within a day.

## Issues

- Install problems: [open an issue here](https://github.com/trackfetch/homebrew-tap/issues)
- Anything else: [trackfetch issues](https://github.com/trackfetch/trackfetch/issues)
