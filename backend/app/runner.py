import subprocess
from app.config import settings

# Edit this list to change the command
CURL_COMMAND = ["curl", "-s", "-i", "https://httpbin.org/get"]

def run_curl() -> dict:
    result = subprocess.run(
        CURL_COMMAND,
        capture_output=True,
        text=True,
        timeout=settings.command_timeout_seconds,
    )
    return {
        "command": " ".join(CURL_COMMAND),
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }
    