## env

please use `uv`

- install uv: https://docs.astral.sh/uv/getting-started/installation/
- install specified python: `uv python install`
- create venv: `uv venv`
- pip install: `uv pip install -r requirements.txt`
- run: `uv run main.py -h`

## usage

```
usage: python3.12 main.py [-h] --repo REPO --pr-number PR_NUMBER [--log-level LOG_LEVEL] [--target TARGET]

Fetch a GitHub pull request by repo and number

options:
  -h, --help            show this help message and exit
  --repo REPO           GitHub repository in owner/name format, e.g. octocat/Hello-World
  --pr-number PR_NUMBER
                        Pull request number, e.g. 123
  --log-level LOG_LEVEL
                        Logging level. Options: debug, info, warning, error, critical (default: info)
  --target TARGET       Output path for saving the fetched pull request. Relative paths are resolved from the
                        command execution directory (cwd).
```
