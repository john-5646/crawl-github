import os
from dataclasses import dataclass


def normalize_url(url: str) -> str:
    return url.strip("/")


@dataclass(frozen=True)
class GitHubConfig:
    url: str
    api_token: str


def get_github_config() -> GitHubConfig:
    url = normalize_url(os.getenv("GITHUB_URL") or "https://api.github.com")
    api_token = os.getenv("GITHUB_TOKEN") or ""

    if not url:
        raise ValueError("Missing GITHUB_URL")

    if not api_token:
        raise ValueError("Missing GITHUB_TOKEN")

    return GitHubConfig(url=url, api_token=api_token)
