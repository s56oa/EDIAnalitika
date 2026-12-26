#!/usr/bin/env python3
"""Runs tests.html in headless Chrome and exits with 1 if any test fails.

No external dependencies. Requires Python 3.8+ and Chrome or Chromium
(set CHROME to its path if it is not found automatically).
"""
import json, os, queue, shutil, subprocess, sys, tempfile, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 120
results = queue.Queue()

# Added to the served copy of tests.html only: reports once the summary badge is final
REPORTER = b"""<script>
const _poll = setInterval(() => {
  if (document.getElementById('sBadge').classList.contains('badge-wait')) return;
  clearInterval(_poll);
  const num = id => Number(document.getElementById(id).textContent);
  fetch('/__result', {method: 'POST', body: JSON.stringify({
    passed: num('sPass'), failed: num('sFail'),
    failures: [...document.querySelectorAll('.icon-fail')].map(e => e.parentNode.textContent)
  })});
}, 200);
</script>"""


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/tests.html':
            return super().do_GET()
        with open(os.path.join(ROOT, 'tests.html'), 'rb') as f:
            body = f.read() + REPORTER
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        results.put(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


def find_chrome():
    names = ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser',
             '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    if os.environ.get('CHROME'):
        names = [os.environ['CHROME']]
    return next((p for p in map(shutil.which, names) if p), None)


def main():
    chrome = find_chrome()
    if not chrome:
        sys.exit('Chrome not found; set the CHROME environment variable')
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Handler, directory=ROOT))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    profile = tempfile.mkdtemp(prefix='edi-tests-')
    browser = subprocess.Popen(
        [chrome, '--headless=new', '--no-first-run', '--window-size=1280,900',
         '--user-data-dir=' + profile, f'http://127.0.0.1:{server.server_port}/tests.html'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        r = results.get(timeout=TIMEOUT)
    except queue.Empty:
        sys.exit(f'No result from the browser within {TIMEOUT} s')
    finally:
        browser.terminate()
        browser.wait()
        server.shutdown()
        shutil.rmtree(profile, ignore_errors=True)
    for line in r['failures']:
        print('FAIL', line)
    print(f"PASSED: {r['passed']}   FAILED: {r['failed']}")
    sys.exit(1 if r['failed'] or not r['passed'] else 0)


if __name__ == '__main__':
    main()
