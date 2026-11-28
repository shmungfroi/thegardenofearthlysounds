"""Shared paths for the Garden's regression suites, so they run from any checkout on any machine.
Override with environment variables: GARDEN_REPO, GARDEN_SHOTS, GARDEN_CHROME.
Defaults: the repo this file lives in; screenshots under /tmp/garden-shots; Chrome found on PATH,
or Playwright's own Chromium if none is installed (CHROME = None)."""
import os, pathlib, shutil
REPO = os.environ.get('GARDEN_REPO') or str(pathlib.Path(__file__).resolve().parents[2])
SERVE = str(pathlib.Path(REPO) / 'dev' / 'serve.py')
SHOTS = os.environ.get('GARDEN_SHOTS') or '/tmp/garden-shots'
CHROME = os.environ.get('GARDEN_CHROME') or shutil.which('google-chrome') or shutil.which('chromium') or None
for d in ('card f2 f3 f4 f5 f6 f7 gloss grass journey mg now nursery pin search stars').split():
    os.makedirs(os.path.join(SHOTS, d), exist_ok=True)
