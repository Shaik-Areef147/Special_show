# BINDU – full-screen night-sky portrait website

Plays the whole animation in one full-screen scene (no code slide, no end card):
starry sky + clouds -> portrait assembles from glowing fragments -> pink blossoms bloom and float away -> "BINDU" is written in glowing script -> stays alive (twinkling stars, drifting petals) and repeats every 26 s.

Controls: click the ↻ button or press **R** to replay, **F** for browser full screen.
Test any moment: `index.html?t=9&freeze=1`   Turn off auto-repeat: `index.html?loop=0`

## Run locally
Double-click `index.html` (or `python3 -m http.server` and open http://localhost:8000).

## Deploy on GitHub + Render (static site, free)
1. Create a GitHub repo and upload ALL files from this folder (keep the `fonts` folder).
2. Render -> New -> Static Site -> pick the repo. Build command: leave empty. Publish directory: `.`
   (render.yaml already says this, so "New -> Blueprint" also works.)

## Deploy on PythonAnywhere
1. Upload the folder (Files tab) e.g. to `/home/YOURNAME/bindu`.
2. Web tab -> Add a new web app -> Flask. In the WSGI file use:
   ```python
   import sys
   sys.path.insert(0, '/home/YOURNAME/bindu')
   from server import app as application
   ```
3. Reload the web app.

## Change things
Name / timing: top of the `<script>` in `index.html` (`NAME`, `TL`).
