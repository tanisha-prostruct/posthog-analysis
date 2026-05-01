import os
import sys
import requests


BASE_URL = "https://us.posthog.com"
PROJECT_ID = 147973
ENDPOINT = f"/api/projects/{PROJECT_ID}/session_recordings/"


def fetch_session_recordings(api_token: str) -> None:
    url = f"{BASE_URL}{ENDPOINT}"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json",
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return

    if response.status_code != 200:
        print(f"Failed to fetch session recordings. Status code: {response.status_code}")
        return

    try:
        data = response.json()
    except ValueError:
        print("Failed to parse response as JSON.")
        return

    recordings = data.get("results", [])
    if not recordings:
        print("No session recordings found.")
        return

    target_path = "/california-structural-engineers/"
    filtered_sessions = [
        recording
        for recording in recordings
        if target_path in (recording.get("start_url") or "")
    ][:10]

    if not filtered_sessions:
        print(f"No session recordings found with start_url containing '{target_path}'.")
        return

    for session in filtered_sessions:
        print(f"start_url: {session.get('start_url')}")
        print(f"recording_duration: {session.get('recording_duration')}")
        print(f"active_seconds: {session.get('active_seconds')}")
        print(f"inactive_seconds: {session.get('inactive_seconds')}")
        print(f"click_count: {session.get('click_count')}")
        print(f"console_error_count: {session.get('console_error_count')}")
        print("-" * 40)


def main() -> None:
    api_token = os.getenv("POSTHOG_API_TOKEN")
    if not api_token:
        print("Missing API token. Set POSTHOG_API_TOKEN environment variable.")
        sys.exit(1)

    fetch_session_recordings(api_token)


if __name__ == "__main__":
    main()
