import os
import argparse
import logging
from typing import Optional


DEFAULT_LOG_LEVEL = 'info'


def parse_log_level(value: str) -> int:
    normalized = value.strip().lower()
    level = getattr(logging, normalized.upper(), None)
    if not isinstance(level, int):
        raise argparse.ArgumentTypeError(
            "Invalid log level. Use one of: debug, info, warning, error, critical"
        )
    return level


class Args(argparse.Namespace):
    repo: str
    pr_number: int
    log_level: int
    target: Optional[str]


def parse_args() -> Args:
    app_name = os.getenv("PY_APP_NAME") or None
    parser = argparse.ArgumentParser(
        prog=app_name,
        description="Fetch a GitHub pull request by repo and number"
    )
    parser.add_argument(
        "--repo",
        type=str,
        required=True,
        help="GitHub repository in owner/name format, e.g. octocat/Hello-World",
    )
    parser.add_argument(
        "--pr-number",
        type=int,
        required=True,
        help="Pull request number, e.g. 123",
    )
    parser.add_argument(
        "--log-level",
        type=parse_log_level,
        default=parse_log_level(DEFAULT_LOG_LEVEL),
        help=f"Logging level. Options: debug, info, warning, error, critical (default: {DEFAULT_LOG_LEVEL})",
    )
    parser.add_argument(
        "--target",
        type=str,
        default=None,
        help=(
            "Output path for saving the fetched pull request. Relative paths are resolved "
            "from the command execution directory (cwd)."
        ),
    )
    return parser.parse_args(namespace=Args())

