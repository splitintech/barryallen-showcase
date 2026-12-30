"""Play the verified release files to completion in Chrome or a booted iOS simulator."""
import argparse
import base64
import json
import queue
import subprocess
import threading
from contextlib import ExitStack
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def playback_page(directory):
    def data_url(name, kind):
        data = base64.b64encode((directory / name).read_bytes()).decode("ascii")
        return f"data:{kind};base64,{data}"

    video = data_url("barryallen-mobile-demo.mp4", "video/mp4")
    poster = data_url("barryallen-mobile-preview.webp", "image/webp")
    return ("""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BarryAllen release playback check</title>
<style>body{margin:0}video{width:100%;max-height:80vh}</style>
<video controls playsinline autoplay muted></video>
<script>
const video = document.querySelector('video');
const poster = new Image();
const samples = new Map();
const canvas = document.createElement('canvas');
canvas.width = 32; canvas.height = 32;
const ctx = canvas.getContext('2d', {willReadFrequently:true});
function report(result) {
  fetch('/result', {method:'POST', headers:{'Content-Type':'application/json'},
    body:JSON.stringify({...result, userAgent:navigator.userAgent})});
}
video.addEventListener('error', () => report({error:'Media error ' + video.error?.code}));
video.addEventListener('timeupdate', () => {
  if (!Number.isFinite(video.duration) || !video.videoWidth) return;
  const progress = video.currentTime / video.duration;
  const stage = progress < 0.2 ? 'start' : progress > 0.85 ? 'end' :
    progress >= 0.35 && progress <= 0.65 ? 'review' : null;
  if (!stage || samples.has(stage)) return;
  ctx.drawImage(video,0,0,32,32);
  const pixels = ctx.getImageData(0,0,32,32).data;
  let fingerprint = 0;
  for (const v of pixels) fingerprint = ((fingerprint * 31) + v) >>> 0;
  samples.set(stage, {second:video.currentTime, fingerprint});
});
video.addEventListener('ended', () => report({duration:video.duration,
  width:video.videoWidth,height:video.videoHeight,posterWidth:poster.naturalWidth,
  frames:Object.fromEntries(samples)}));
poster.onerror = () => report({error:'Poster decode failed'});
poster.onload = () => {
  video.poster = poster.src;
  video.src = VIDEO;
  video.muted = true;
  video.play().catch(error => report({error:String(error)}));
};
poster.src = POSTER;
</script>""".replace("VIDEO;", json.dumps(video) + ";")
            .replace("POSTER;", json.dumps(poster) + ";")).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, help="Directory from check_release.py --output")
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--chrome", help="Path to the installed Chrome executable")
    target.add_argument("--simulator", help="UDID of a booted iPhone simulator")
    args = parser.parse_args()
    page = playback_page(args.media)
    received = queue.Queue()

    class PlaybackHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/":
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)

        def do_POST(self):
            size = int(self.headers.get("Content-Length", 0))
            if self.path != "/result" or not 0 < size <= 8192:
                self.send_error(400)
                return
            result = json.loads(self.rfile.read(size))
            self.send_response(204)
            self.end_headers()
            received.put(result)

        def log_message(self, *_args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), PlaybackHandler) as server, ExitStack() as cleanup:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        address = f"http://127.0.0.1:{server.server_port}/"
        try:
            if args.simulator:
                subprocess.run(["xcrun", "simctl", "openurl", args.simulator, address], check=True)
            else:
                from playwright.sync_api import sync_playwright
                playwright = cleanup.enter_context(sync_playwright())
                browser = playwright.chromium.launch(executable_path=args.chrome, timeout=90000,
                                                     args=["--autoplay-policy=no-user-gesture-required"])
                cleanup.callback(browser.close)
                browser.new_page().goto(address, wait_until="domcontentloaded")
            try:
                result = received.get(timeout=110)
            except queue.Empty:
                raise SystemExit("The browser did not report completed playback within 110 seconds")
            print(json.dumps(result, indent=2))
            frames = result.get("frames", {})
            if (result.get("error") or result.get("duration", 0) <= 0 or result.get("width", 0) <= 0
                    or result.get("height", 0) <= 0 or result.get("posterWidth", 0) <= 0
                    or set(frames) != {"start", "review", "end"}
                    or len({frame["fingerprint"] for frame in frames.values()}) < 2):
                raise SystemExit("The poster, decoded frames or end of playback could not be verified")
            if args.simulator and not all(token in result["userAgent"] for token in ("iPhone", "Mobile", "Safari")):
                raise SystemExit("Expected iPhone Safari on the selected simulator")
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
