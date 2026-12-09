"""Browser regression test for the playground output pane.

The pane must show a program's stdout even when the same program also raises a
runtime error; it used to blank the pane whenever stderr was non-empty.
"""

import json
import shutil
import socket
import subprocess
import sys
import textwrap
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLAYWRIGHT = ROOT / ".opencode" / "node_modules" / "playwright" / "index.mjs"

pytestmark = pytest.mark.skipif(
    shutil.which("bun") is None or not PLAYWRIGHT.exists(),
    reason="requires bun and the vendored playwright package",
)


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def wait_for_server(port: int) -> None:
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=0.5):
                return
        except (urllib.error.URLError, ConnectionError):
            time.sleep(0.05)
    raise AssertionError("playground server did not start")


def test_output_pane_shows_stdout_and_runtime_error() -> None:
    port = free_port()
    server = subprocess.Popen(
        [sys.executable, "playground/server.py", str(port)],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        wait_for_server(port)
        script = textwrap.dedent(
            f"""
            import {{ chromium }} from "./.opencode/node_modules/playwright/index.mjs";
            const browser = await chromium.launch();
            try {{
              const page = await browser.newPage();
              await page.goto("http://127.0.0.1:{port}/");
              const program =
                "hallucinate(\\u201cbefore the crash\\u201d)\\u2728\\n" +
                "hallucinate(1 / 0)\\u2728\\n";
              await page.locator("#source").fill(program);
              await page.locator("#run").click();
              await page.waitForFunction(() =>
                document.querySelector("#output").textContent.includes("before the crash")
              );
              const output = page.locator("#output");
              console.log(JSON.stringify({{
                text: await output.textContent(),
                errors: await output.locator(".err").count(),
              }}));
            }} finally {{
              await browser.close();
            }}
            """
        )
        completed = subprocess.run(
            ["bun", "-"],
            input=script,
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if completed.returncode != 0 and "Executable doesn't exist" in completed.stderr:
            pytest.skip("Playwright's browser is not installed")
        assert completed.returncode == 0, completed.stderr
        result = json.loads(completed.stdout)
        assert result["text"] == (
            "before the crash\nSlopLang runtime error at line 2: division by zero\n"
        )
        assert result["errors"] == 1
    finally:
        server.terminate()
        server.wait(timeout=10)
