"""Create the files for a new day and download its puzzle input.

The session cookie and contact email live in ~/.config/aoc/ (outside the repo)
so they never get committed:
    session  - value of the adventofcode.com `session` cookie
    contact  - email sent in the User-Agent header, as the AoC site asks of tools

AOC_SESSION_COOKIE, when set, takes priority over the saved cookie.
"""

import getpass
import os
import shutil
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

AOC_URL = "https://adventofcode.com"
REPO_URL = "github.com/CalSimmon/advent-of-code"
# Puzzles unlock at midnight US Eastern (UTC-5 in December).
AOC_TZ = timezone(timedelta(hours=-5))

CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"), "aoc")
SESSION_FILE = CONFIG_DIR / "session"
CONTACT_FILE = CONFIG_DIR / "contact"


def today():
    """Day of the month in AoC's timezone, if it's December."""
    now = datetime.now(AOC_TZ)
    if now.month != 12:
        sys.exit("It isn't December, so pass a day number, e.g. -n 4")
    return now.day


def scaffold(year, day, base_path):
    if not 1 <= day <= 25:
        sys.exit(f"Day must be between 1 and 25, got {day}")

    print(f"--- Setting up {year} day {day} ---")
    solution = Path(base_path, "solutions", f"day_{day:02d}.py")
    inputs = Path(base_path, "inputs", f"day_{day:02d}")

    if solution.exists():
        print(f"Kept      {solution.relative_to(base_path)} (already exists)")
    else:
        shutil.copy(Path(base_path, "tmpl", "day_tmpl.py"), solution)
        print(f"Created   {solution.relative_to(base_path)}")

    inputs.mkdir(parents=True, exist_ok=True)
    example = inputs / "example1.txt"
    if example.exists():
        print(f"Kept      {example.relative_to(base_path)} (already exists)")
    else:
        example.touch()
        print(f"Created   {example.relative_to(base_path)}")

    input_file = inputs / "input.txt"
    if input_file.exists() and input_file.stat().st_size > 0:
        print(f"Kept      {input_file.relative_to(base_path)} (already downloaded)")
        return

    text = fetch_input(year, day)
    if text is not None:
        input_file.write_text(text)
        print(f"Fetched   {input_file.relative_to(base_path)}")


def fetch_input(year, day):
    unlock = datetime(year, 12, day, tzinfo=AOC_TZ)
    if datetime.now(AOC_TZ) < unlock:
        local = unlock.astimezone().strftime("%b %d %H:%M %Z")
        print(f"Skipped   input: day {day} opens at {local}. Run -n {day} again then.")
        return None

    from_env = bool(os.environ.get("AOC_SESSION_COOKIE"))
    session = os.environ.get("AOC_SESSION_COOKIE") or read_config(SESSION_FILE)
    if not session:
        session = ask_for_session("No AoC session cookie saved yet.")
        if not session:
            return None

    # Try the cookie we have; if AoC rejects a saved one, ask for a new one once.
    for attempt in (1, 2):
        try:
            return download(year, day, session)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"Skipped   input: AoC has no day {day} for {year} (404).")
                return None
            # AoC answers 400 for a missing or expired session cookie, and 500
            # for one that isn't a valid session value at all.
            if e.code not in (400, 500):
                print(f"Skipped   input: AoC returned HTTP {e.code} {e.reason}.")
                return None
            if from_env:
                print(f"Skipped   input: AoC rejected AOC_SESSION_COOKIE (HTTP {e.code}).")
                return None
            if attempt == 2:
                print(f"Skipped   input: AoC rejected the new cookie too (HTTP {e.code}).")
                return None
            session = ask_for_session(
                f"AoC rejected the saved session cookie (HTTP {e.code})."
            )
            if not session:
                return None
        except urllib.error.URLError as e:
            print(f"Skipped   input: couldn't reach AoC ({e.reason}).")
            return None


def download(year, day, session):
    request = urllib.request.Request(
        f"{AOC_URL}/{year}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": user_agent()},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode()


def user_agent():
    contact = read_config(CONTACT_FILE)
    if not contact and sys.stdin.isatty():
        contact = input("Contact email for the AoC User-Agent header: ").strip()
        if contact:
            save_config(CONTACT_FILE, contact)
    return f"{REPO_URL} by {contact}" if contact else REPO_URL


def ask_for_session(reason):
    if not sys.stdin.isatty():
        print(f"Skipped   input: {reason} Run in a terminal to paste one,")
        print(f"          or save it to {SESSION_FILE}.")
        return None
    print(reason)
    print("Copy it from your browser: DevTools > Application > Cookies >")
    print("https://adventofcode.com > value of 'session'.")
    session = getpass.getpass("Paste session cookie (hidden): ").strip()
    if session:
        save_config(SESSION_FILE, session)
        print(f"Saved cookie to {SESSION_FILE}")
    return session or None


def read_config(path):
    try:
        return path.read_text().strip() or None
    except FileNotFoundError:
        return None


def save_config(path, value):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.touch(mode=0o600, exist_ok=True)
    path.chmod(0o600)
    path.write_text(value + "\n")
