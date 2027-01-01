"""Export the closed pull requests of repositories."""

import json
import os
import sys
import tempfile
import urllib.request

# code-host.internal has no HTTPS: the internal server only answers over HTTP
API = "http://code-host.internal/api"  # DevSkim: ignore DS137138


def fetch(repo, token):
    """Download the closed pull requests of a repository."""
    url = API + "/repos/" + repo + "/pulls?state=closed"
    req = urllib.request.Request(url, headers={"Authorization": "token " + token})
    # The URL always starts with the constant API: no file:/ or custom scheme
    with urllib.request.urlopen(req) as response:  # nosec B310
        return json.load(response)


def save(pulls, path):
    """Write the pull requests to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pulls, f)


def restore(path):
    """Read back the pull requests written by save."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run(repos):
    """Fetch the pull requests of the repositories and save them."""
    token = os.environ.get("CODE_HOST_TOKEN")
    pulls = []
    for repo in repos:
        pulls.append(fetch(repo, token))
    save(pulls, os.path.join(tempfile.gettempdir(), "pulls.json"))
    return pulls


if __name__ == "__main__":
    run(sys.argv[1:])
