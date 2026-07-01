from dotenv import load_dotenv

load_dotenv()

import os
import sys

# add the absolute path of the directory containing main.py to the Python search path
script_dir = os.path.dirname(os.path.abspath(__file__))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

import logging
from app.args import parse_args
from app.config import get_github_config
from app.exports import export_pull_request
from app.github_client import fetch_pull_request
from yaspin import yaspin


def main() -> None:
    args = parse_args()
    logging.basicConfig(level=args.log_level)

    github_config = get_github_config()

    with yaspin(text="Fetching pull request from GitHub...", color="cyan"):
        pull_request = fetch_pull_request(github_config, args.repo, args.pr_number)

    export_pull_request(pull_request, args.target)


if __name__ == "__main__":
    main()
