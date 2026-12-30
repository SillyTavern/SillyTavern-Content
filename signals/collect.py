"""Collects public numbers about every extension on the list: stars, last change, version, newest release.

GitHub does not say how many stars a repository had last month. So the stars of each day are kept in
history.json, and signals.json has the numbers that SillyTavern shows. Both files are written into the
folder given as argument. Nothing is written if GitHub could not answer.

Nobody reviews what an author changes in a repository. So only numbers, dates and version numbers are
taken over, and never a text or an address.

Needs a GitHub token that can read public repositories in GITHUB_TOKEN.
Usage: python signals/collect.py <folder> [--import <folder with daily files>]
"""
import argparse
import datetime
import json
import os
import re
import urllib.request

EXTENSIONS_FILE = "extensions.json"
API_URL = "https://api.github.com/graphql"
BATCH_SIZE = 50
TREND_DAYS = 30
# A missed day is fine. If no day close to a month ago is known, there is no trend.
TREND_TOLERANCE = 7
# For example 1.2.0 or 2.0.0-beta.1
VERSION = re.compile(r"\d{1,8}(\.\d{1,8}){0,3}(-(alpha|beta|rc|pre|dev)(\.?\d{1,8})?)?", re.ASCII)
FIELDS = """databaseId stargazerCount isArchived
    defaultBranchRef { target { ... on Commit { committedDate } } }
    latestRelease { publishedAt }
    manifest: object(expression: "HEAD:manifest.json") { ... on Blob { text } }"""


def load(path, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save(path, data):
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as file:
        json.dump(data, file, indent=1, ensure_ascii=False)
        file.write("\n")
    os.replace(path + ".tmp", path)


def get_repository(url):
    match = re.fullmatch(r"https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?", url, re.IGNORECASE)
    return match.groups() if match else None


def ask_github(repositories, token):
    """Returns the answer for each repository. None means that it does not exist, or is not public anymore."""
    result = {}
    for start in range(0, len(repositories), BATCH_SIZE):
        batch = repositories[start:start + BATCH_SIZE]
        parts = [f"r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{ {FIELDS} }}" for i, (owner, name) in enumerate(batch)]
        request = urllib.request.Request(API_URL, json.dumps({"query": "{" + "\n".join(parts) + "}"}).encode(), {
            "Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "extension-signals"})
        with urllib.request.urlopen(request, timeout=60) as response:
            answer = json.load(response)
        failed = [x for x in answer.get("errors", []) if x.get("type") != "NOT_FOUND"]
        if failed or not answer.get("data"):
            raise SystemExit(f"GitHub could not answer, nothing was changed: {failed}")
        for i, repository in enumerate(batch):
            result[repository] = answer["data"][f"r{i}"]
    return result


def get_trend(stars_by_day, today):
    """Returns the stars gained in the last 30 days, or None if there is no number from that time."""
    wanted = today - datetime.timedelta(days=TREND_DAYS)
    oldest = wanted - datetime.timedelta(days=TREND_TOLERANCE)
    days = [x for x in stars_by_day if oldest.isoformat() <= x <= wanted.isoformat()]
    return stars_by_day[today.isoformat()] - stars_by_day[max(days)] if days else None


def get_version(manifest):
    """Returns the version in the text of a manifest.json, or None if there is none, or if it is not a version number."""
    try:
        version = json.loads(manifest["text"].removeprefix("\ufeff"))["version"]
    except (TypeError, KeyError, AttributeError, ValueError):
        return None
    return version if isinstance(version, str) and VERSION.fullmatch(version) else None


def update(answers, history, today, now):
    """Adds today to the history, and returns what signals.json has to contain."""
    signals = {}
    for (owner, name), answer in answers.items():
        if answer is None:
            print(f"Not found: {owner}/{name}")
            continue
        # The number of a repository stays the same when it is renamed
        stars_by_day = history.setdefault(str(answer["databaseId"]), {})
        stars_by_day[today.isoformat()] = answer["stargazerCount"]
        signal = {"stars": answer["stargazerCount"], "archived": answer["isArchived"]}
        trend = get_trend(stars_by_day, today)
        if trend is not None:
            signal["trend"] = trend
        branch, release = answer["defaultBranchRef"], answer["latestRelease"]
        # The author sets the date of a commit. One in the future would stay at the top
        if branch and branch["target"]["committedDate"] <= now:
            signal["changed"] = branch["target"]["committedDate"]
        version = get_version(answer["manifest"])
        if version:
            signal["version"] = version
        if release:
            signal["release"] = {"date": release["publishedAt"]}
        signals[f"github.com/{owner}/{name}".lower()] = signal
    return {"updated": now, "repositories": signals}


def import_days(folder, history):
    """Adds the files of an earlier collection, named by their day. Days that are known already stay."""
    for file in sorted(os.listdir(folder)):
        if re.fullmatch(r"\d{4}-\d\d-\d\d\.json", file):
            for repository in load(os.path.join(folder, file), {})["repos"]:
                history.setdefault(str(repository["id"]), {}).setdefault(file[:-len(".json")], repository["stars"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder")
    parser.add_argument("--import", dest="days")
    args = parser.parse_args()

    history_file = os.path.join(args.folder, "history.json")
    history = load(history_file, {})
    if args.days:
        import_days(args.days, history)
    repositories = [get_repository(x["url"]) for x in load(EXTENSIONS_FILE, [])]
    answers = ask_github([x for x in dict.fromkeys(repositories) if x], os.environ["GITHUB_TOKEN"])
    now = datetime.datetime.now(datetime.timezone.utc)
    signals = update(answers, history, now.date(), now.strftime("%Y-%m-%dT%H:%M:%SZ"))
    if len(signals["repositories"]) < len(answers) / 2:
        raise SystemExit("More than half of the repositories were not found, nothing was changed")
    save(history_file, {x: dict(sorted(history[x].items())) for x in sorted(history, key=int)})
    save(os.path.join(args.folder, "signals.json"), signals)
    print(f"{len(signals['repositories'])} of {len(answers)} repositories")


if __name__ == "__main__":
    main()
