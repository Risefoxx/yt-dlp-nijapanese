# yt-dlp-nijapanese

A yt-dlp plugin that adds support for downloading videos from [nijapanese.com](https://nijapanese.com).

## Features
- Downloads free videos in all available qualities
- Supports downloading Japanese subtitles
- Uses the real video title for the output filename

## Limitations

Members-only videos are not supported. Attempting to download one will raise an error.

## Installation

Requires [yt-dlp](https://github.com/yt-dlp/yt-dlp) to already be installed.

```
pip install --upgrade "yt-dlp-nijapanese @ git+https://github.com/Risefoxx/yt-dlp-nijapanese"
```

## Usage
```
yt-dlp "https://nijapanese.com/video/1462"
```
To embed subs into the video, use the `--embed-subs` and `--sub-langs all` flags:
```
yt-dlp --embed-subs --sub-langs all "https://nijapanese.com/video/1462"
```
