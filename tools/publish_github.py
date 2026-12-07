"""Narrow GitHub publishing helper. Credentials stay in memory and curl stdin."""
from pathlib import Path
import argparse
import json
import os
import subprocess

OWNER = "LiQianyu-CUHK"
REPO = "form-frame-v11"
ROOT = Path(__file__).resolve().parents[1]


def request(method, path, body=None):
    result = subprocess.run(["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n", text=True, capture_output=True,
        env=os.environ | {"GIT_TERMINAL_PROMPT": "0"}, timeout=15, check=True)
    credential = dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)
    token = credential.get("password")
    if not token:
        raise RuntimeError("Sign in to GitHub before publishing")
    def quote(value):
        return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'
    config = "\n".join([
        "url = " + quote("https://api.github.com" + path),
        "request = " + quote(method),
        "header = " + quote("Authorization: Bearer " + token),
        'header = "Accept: application/vnd.github+json"',
        'header = "X-GitHub-Api-Version: 2022-11-28"',
        'header = "Content-Type: application/json"',
        'silent', 'show-error', 'write-out = "\\n%{http_code}"',
    ])
    if body is not None:
        config += "\ndata-binary = " + quote(json.dumps(body))
    response = subprocess.run(["curl", "--config", "-", "--max-time", "40"],
        input=config + "\n", text=True, capture_output=True, timeout=45, check=True)
    content, code = response.stdout.rsplit("\n", 1)
    return int(code), json.loads(content) if content else {}


def main(action):
    if action == "inspect":
        code, user = request("GET", "/user")
        assert code == 200 and user["login"] == OWNER
        code, repo = request("GET", f"/repos/{OWNER}/{REPO}")
        print(json.dumps({"owner": OWNER, "user_id": user["id"], "repository_status": code,
                          "repository": repo.get("html_url")}))
    elif action == "create":
        code, existing = request("GET", f"/repos/{OWNER}/{REPO}")
        if code != 404:
            raise RuntimeError(f"Refusing to replace an existing repository (status {code})")
        code, repo = request("POST", "/user/repos", {
            "name": REPO, "description": "Form / Frame: creative research, saved v11 examples, advertising graphs and archived GNN results.",
            "private": False, "auto_init": False, "has_wiki": False, "has_projects": False})
        assert code == 201, repo.get("message", str(code))
        (ROOT / ".publish-state.json").write_text(json.dumps({"repository": repo["html_url"], "default_branch": "main"}))
        print(json.dumps({"created": repo["html_url"]}))
    elif action == "pages":
        code, existing = request("GET", f"/repos/{OWNER}/{REPO}/pages")
        if code == 404:
            code, existing = request("POST", f"/repos/{OWNER}/{REPO}/pages", {
                "source": {"branch": "main", "path": "/"}, "build_type": "legacy"})
        assert code in (200, 201), existing.get("message", str(code))
        print(json.dumps({key: existing.get(key) for key in ["html_url", "status", "source", "build_type"]}))
    elif action == "status":
        code, pages = request("GET", f"/repos/{OWNER}/{REPO}/pages")
        assert code == 200, pages.get("message", str(code))
        code, build = request("GET", f"/repos/{OWNER}/{REPO}/pages/builds/latest")
        print(json.dumps({"pages_url": pages.get("html_url"), "status": pages.get("status"),
                          "build_status": build.get("status"), "error": build.get("error"),
                          "commit": build.get("commit")}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["inspect", "create", "pages", "status"])
    main(parser.parse_args().action)
