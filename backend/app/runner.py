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
    

def run_command(args: list[str], secrets: list[str] = []) -> dict:
    result = subprocess.run(
        args,
        capture_output=True,
        text=True,
        timeout=settings.command_timeout_seconds,
    )
    command = " ".join(args)
    for secret in secrets:
        command = command.replace(secret, "***")
    return {
        "command": command,
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }

def run_discord_user(user_id: str) -> dict:
    return run_command(
        [
            "curl", "-s", "-i",
            "-H", f"Authorization: Bot {settings.bot_token}",
            f"https://discord.com/api/v10/users/{user_id}",
        ],
        secrets=[settings.bot_token],
    )


# dedecut nb server from 3rd p bot 