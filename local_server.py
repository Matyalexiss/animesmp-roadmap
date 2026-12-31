import json
import subprocess
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data.json"
HOST = "127.0.0.1"
PORT = 8765


def run_git(args):
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


class RoadmapHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/ping":
            self.send_json(200, {"ok": True, "mode": "local-git", "user": "Matyalexiss"})
            return
        super().do_GET()

    def do_POST(self):
        if self.path.split("?")[0] != "/api/publish":
            self.send_json(404, {"ok": False, "error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8")
            data = json.loads(raw)
            if not isinstance(data, dict) or "checklistSections" not in data or "phases" not in data:
                self.send_json(400, {"ok": False, "error": "JSON inválido"})
                return

            DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

            add_res = run_git(["add", "data.json"])
            if add_res.returncode != 0:
                self.send_json(500, {"ok": False, "error": add_res.stderr.strip() or "git add falló"})
                return

            msg = f"Update AnimeSMP roadmap ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
            commit_res = run_git(["commit", "-m", msg])
            if commit_res.returncode != 0 and "nothing to commit" not in (commit_res.stdout + commit_res.stderr).lower():
                self.send_json(500, {"ok": False, "error": commit_res.stderr.strip() or "git commit falló"})
                return

            push_res = run_git(["push", "origin", "main"])
            if push_res.returncode != 0:
                gh_cmd = Path(r"C:\Users\Mathias\.gemini\config\plugins\github\skills\github\scripts\gh.cmd")
                if gh_cmd.exists():
                    subprocess.run([str(gh_cmd), "auth", "setup-git"], capture_output=True)
                    push_res = run_git(["push", "origin", "main"])
            if push_res.returncode != 0:
                self.send_json(500, {"ok": False, "error": push_res.stderr.strip() or "git push falló"})
                return

            self.send_json(200, {"ok": True, "message": "Publicado y subido a GitHub"})
        except Exception as exc:
            self.send_json(500, {"ok": False, "error": str(exc)})


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), RoadmapHandler)
    print(f"Editor local AnimeSMP en http://{HOST}:{PORT}/ (Ctrl+C para cerrar)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
