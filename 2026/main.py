import argparse
import importlib
import logging
import sys
import time
from pathlib import Path

import scaffold

SCRIPT_PATH = Path(__file__).resolve().parent
YEAR = int(SCRIPT_PATH.name)
INPUT_PATH = Path(SCRIPT_PATH, "inputs")

parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("-d", "--day", type=int, help="Day number to run")
group.add_argument("-a", "--all", action="store_true", help="Run all days")
group.add_argument(
    "-n",
    "--new",
    type=int,
    nargs="?",
    const=0,
    metavar="DAY",
    help="Create files for a new day and fetch its input (default: today)",
)
parser.add_argument("-t", "--test", action="store_true", help="Run example test")
parser.add_argument(
    "-p", "--part", type=int, choices=[1, 2], help="Optional: Part 1 or 2"
)
parser.add_argument(
    "-e",
    "--example",
    type=int,
    nargs="?",
    const=1,
    default=None,
    help="Optional: Run with example input (default: 1)",
)
parser.add_argument(
    "-b", "--bench", action="store_true", help="Show only answers and time each part"
)

args = parser.parse_args()

logging.basicConfig(
    level=logging.INFO if args.bench else logging.DEBUG,
    format="%(message)s",
    stream=sys.stdout,
)
log = logging.getLogger(__name__)


def get_input_file_name(day, example):
    if not example:
        return Path(INPUT_PATH, f"day_{day:02d}/input.txt")
    else:
        return Path(INPUT_PATH, f"day_{day:02d}/example{example}.txt")


def run_day(day_number, part=None, example=None, test=False, bench=False):
    try:
        module = importlib.import_module(f"solutions.day_{day_number:02d}")
    except ModuleNotFoundError:
        print(f"Day {day_number} not implemented")
        return False

    if test:
        module.test(part=part, input_path=get_input_file_name(day_number, 1))
        return True

    start = time.perf_counter()
    with open(get_input_file_name(day_number, example), "r") as f:
        parsed_data = module.parse_input(f.read())
    parse_ms = (time.perf_counter() - start) * 1000

    results = []  # (answer line, milliseconds)
    for n, part_fn in ((1, module.part1), (2, module.part2)):
        if part not in (None, n):
            continue
        log.debug("%s--- PART %s ---", "\n" if results else "", n)
        part_start = time.perf_counter()
        answer = part_fn(parsed_data)
        part_ms = (time.perf_counter() - part_start) * 1000
        results.append((f"PART{n} - " + module.ANSWERS[n].format(answer), part_ms))
    total_ms = (time.perf_counter() - start) * 1000

    log.debug("\n--- ANSWERS ---")
    if bench:
        width = max(len(line) for line, _ in results)
        for line, ms in results:
            log.info("%s  (%.3f ms)", line.ljust(width), ms)
        log.info("Parse %.3f ms | Total %.3f ms", parse_ms, total_ms)
    else:
        for line, _ in results:
            log.info(line)
    return True


if args.new is not None:
    scaffold.scaffold(YEAR, args.new or scaffold.today(), SCRIPT_PATH)
elif args.all:
    implemented = sorted(
        int(path.stem.removeprefix("day_"))
        for path in Path(SCRIPT_PATH, "solutions").glob("day_[0-9][0-9].py")
    )
    for day in implemented:
        print(f"--- Day {day} ---")
        run_day(day, args.part, args.example, bench=args.bench)
        print()
else:
    if args.bench:
        print(f"--- Day {args.day} ---")
    run_day(args.day, args.part, args.example, args.test, args.bench)
