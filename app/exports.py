import json
import os


def resolve_target_path(target: str) -> str:
    # Resolve relative paths from the directory where the command is executed.
    cwd = os.getcwd()
    if os.path.isabs(target):
        return target
    return os.path.abspath(os.path.join(cwd, target))


def save_payload(payload: object, target_path: str) -> None:
    parent_dir = os.path.dirname(target_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(target_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")


def export_pull_request(pull_request: object, target: str | None = None) -> None:
    payload = getattr(pull_request, "raw_data", pull_request)
    if target:
        target_path = resolve_target_path(target)
        save_payload(payload, target_path)
        print(f"Saved pull request to: {target_path}")
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
