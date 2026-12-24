import time
from pathlib import Path
from build_site import build, MARKDOWN

last_saved = MARKDOWN.stat().st_mtime_ns
while True:
    time.sleep(0.5)
    current = MARKDOWN.stat().st_mtime_ns
    if current != last_saved:
        try:
            build()
            last_saved = current
            print('Updated index.html from posts.md', flush=True)
        except (OSError, ValueError) as error:
            print(f'Waiting for a complete Markdown save: {error}', flush=True)
