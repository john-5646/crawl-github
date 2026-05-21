from github import Auth, Github

from app.config import GitHubConfig


def create_github_client(config: GitHubConfig) -> Github:
    auth = Auth.Token(config.api_token)

    if config.url == "https://api.github.com":
        return Github(auth=auth)

    return Github(base_url=config.url, auth=auth)


def _to_raw_list(items) -> list[dict]:
    return [item.raw_data for item in items]


def _author_login(raw: dict) -> str | None:
    user = raw.get("user") or {}
    return user.get("login")


def _flatten_issue_comment(raw: dict) -> dict:
    return {
        "message_id": raw.get("id"),
        "message_type": "issue_comment",
        "reply_to_message_id": None,
        "author": _author_login(raw),
        "body": raw.get("body"),
        "path": None,
        "line": None,
        "created_at": raw.get("created_at"),
    }


def _flatten_review_comment(raw: dict) -> dict:
    return {
        "message_id": raw.get("id"),
        "message_type": "review_comment",
        "reply_to_message_id": raw.get("in_reply_to_id"),
        "author": _author_login(raw),
        "body": raw.get("body"),
        "path": raw.get("path"),
        "line": raw.get("line") or raw.get("original_line") or raw.get("position"),
        "created_at": raw.get("created_at"),
    }


def _flatten_review(raw: dict) -> dict:
    return {
        "message_id": raw.get("id"),
        "message_type": "review",
        "reply_to_message_id": None,
        "author": _author_login(raw),
        "body": raw.get("body"),
        "path": None,
        "line": None,
        "created_at": raw.get("submitted_at") or raw.get("created_at"),
    }


def _sort_by_created_at(messages: list[dict]) -> list[dict]:
    return sorted(messages, key=lambda x: x.get("created_at") or "")


def _build_pr_basic(raw: dict, repo_full_name: str) -> dict:
    return {
        "repo": repo_full_name,
        "number": raw.get("number"),
        "title": raw.get("title"),
        "body": raw.get("body"),
        "state": raw.get("state"),
        "author": _author_login(raw),
        "draft": raw.get("draft"),
        "created_at": raw.get("created_at"),
        "updated_at": raw.get("updated_at"),
        "closed_at": raw.get("closed_at"),
        "merged_at": raw.get("merged_at"),
    }


def fetch_pull_request(config: GitHubConfig, repo_full_name: str, pr_number: int):
    client = create_github_client(config)
    repo = client.get_repo(repo_full_name)
    pull_request = repo.get_pull(pr_number)

    # GitHub PR raw payload only contains comment counters, not full comment bodies.
    issue_comments = _to_raw_list(pull_request.get_issue_comments())
    review_comments = _to_raw_list(pull_request.get_review_comments())
    reviews = _to_raw_list(pull_request.get_reviews())

    comments_flattened = _sort_by_created_at(
        [_flatten_issue_comment(item) for item in issue_comments]
        + [_flatten_review_comment(item) for item in review_comments]
        + [_flatten_review(item) for item in reviews if item.get("body")]
    )

    payload = {
        "pr": _build_pr_basic(pull_request.raw_data, repo_full_name),
        "comments_flattened": comments_flattened,
    }

    return payload
