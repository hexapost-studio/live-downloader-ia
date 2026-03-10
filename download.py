#!/usr/bin/env python3
import sys
import shutil
import yt_dlp

def check_ffmpeg():
    """Verify that ffmpeg is installed, as yt-dlp needs it for merging high-quality streams."""
    if shutil.which("ffmpeg") is None:
        print("Warning: 'ffmpeg' was not found on your system!")
        print("yt-dlp requires ffmpeg to merge the best quality video and audio streams.")
        print()
        if sys.platform == "darwin":  # Mac
            print("To install on Mac, run: brew install ffmpeg")
        elif sys.platform.startswith("linux"): # Linux
            print("To install on Linux (Ubuntu/Debian), run: sudo apt install ffmpeg")
        print("Continuing without ffmpeg may result in degraded quality or format errors.\n")
        return False
    return True

import os
import argparse

def download_video(url, download_type, custom_format):
    """
    Downloads a video/audio using yt-dlp with flexible, modular options.
    """
    if download_type == 'audio':
        output_path = "%(title)s_%(upload_date)s.%(ext)s"
        default_format = 'bestaudio/best'
        merge_format = 'mp3'
    elif download_type == 'notebooklm':
        # Optimized specifically for NotebookLM (Voice focus + text transcripts)
        output_path = "%(title)s_NotebookLM_%(upload_date)s.%(ext)s"
        default_format = 'bestaudio/best'
        merge_format = 'mp3'
    else:
        output_path = "%(title)s_%(upload_date)s.%(ext)s"
        # Prefer highly compressed AV1 or VP9 codecs for 720p to save massive disk space
        default_format = 'bestvideo[vcodec^=av01][height<=720]+bestaudio/bestvideo[vcodec^=vp9][height<=720]+bestaudio/bestvideo[height<=720]+bestaudio/best[height<=720]'
        merge_format = 'mp4'

    # Use the requested format or fallback to the smart defaults
    final_format = custom_format if custom_format else default_format

    ydl_opts = {
        'format': final_format,
        'outtmpl': output_path,
        'embed_metadata': True,
        
        # --- ANTI-BAN & STEALTH OPTIMIZATIONS ---
        'sleep_requests': 1.5,
        'sleep_interval': 2,
        'max_sleep_interval': 7,
        'sleep_subtitles': 1,
        'force_ipv4': True,
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9,fr;q=0.8',
        },
        
        # --- PERSISTENCE & RESILIENCE ---
        'retries': 'infinite',
        'fragment_retries': 'infinite',
        'extractor_retries': 'infinite',
        'retry_sleep': 'exp=1:3600',
        
        'progress_hooks': [lambda d: print(f"Status: {d['status']}, {d.get('_default_template', '')}") if d['status'] == 'downloading' else None],
        'quiet': False,
        'noprogress': False,
    }
    
    # If not audio/notebooklm, we merge video+audio
    if download_type not in ['audio', 'notebooklm']:
         ydl_opts['merge_output_format'] = merge_format

    # --- NOTEBOOKLM SPECIFIC OPTIMIZATIONS ---
    if download_type == 'notebooklm':
        print("Applying NotebookLM extreme optimizations (64k MP3 + Auto-Subtitles)...")
        ydl_opts.update({
            # Try to grab subtitles for instant LLM processing
            'writesubtitles': True,
            'writeautomaticsub': True,
            'subtitleslangs': ['fr', 'en', 'all'], # Try French, then English, then grab everything
            # Force small audio format
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '64', # 64kbps is perfect for voice and incredibly small
            }],
        })
    elif download_type == 'audio':
        ydl_opts.update({
             'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192', # High quality for normal audio
            }],
        })

    # --- LIVE SPECIFIC OPTIMIZATIONS ---
    if download_type == 'live':
        print("Applying optimizations specific to long live streams...")
        ydl_opts.update({
            'hls_use_mpegts': True,            # MpegTS for corruption resistance on Ctrl+C
            'live_from_start': True,           # Grab DVR buffer
            'nopart': True,                    # Avoid .part
            'skip_unavailable_fragments': True,# Don't crash on missing chunks
            'concurrent_fragment_downloads': 4,
            'continuedl': True, 
            'wait_for_video': (10, 300),
        })

    if os.path.exists('cookies.txt'):
        print("Found cookies.txt! Using it for authentication to bypass restrictions.")
        ydl_opts['cookiefile'] = 'cookies.txt'

    print(f"Starting {download_type} download for: {url}")
    print(f"Format: {final_format}")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
             ydl.download([url])
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Modular Video Downloader")
    parser.add_argument("url", help="URL to download")
    parser.add_argument("--type", choices=['live', 'vod', 'audio', 'notebooklm'], default='live', help="Type of download to optimize for (default: live)")
    parser.add_argument("--format", help="Override default yt-dlp format selection")
    
    check_ffmpeg()
    args = parser.parse_args()
    
    download_video(args.url, args.type, args.format)

