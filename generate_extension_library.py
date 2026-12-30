"""Builds extension-library.json, the list that the extension library in SillyTavern downloads.

It joins the entries of extensions.json with their pages in listings/ and the tags in tags.json.
Everything is checked first. If something is wrong, all problems are printed and no file is written.
"""
import json
import os
import re

EXTENSIONS_FILE = "extensions.json"
TAGS_FILE = "tags.json"
LISTINGS_FOLDER = "listings"
OUTPUT_FILE = "extension-library.json"
LIST_NAME = "SillyTavern"
# Stars and dates, written once a day by .github/workflows/extension-signals.yml
SIGNALS_PATH = "../signals/signals.json"

QUESTIONS = ("network", "cost", "data", "tools", "code", "plugin")
ANSWERS = ("yes", "no", "depends")
PICTURE_TYPES = (".webp", ".png", ".jpg", ".jpeg", ".gif")
MAX_PICTURE_SIZE = 300 * 1024

# The longest text, and for lists the most entries, that SillyTavern shows
TEXTS = {"about": 3000, "docs": 2000}
LISTS = {"keywords": (20, 50), "steps": (20, 500), "notes": (20, 500), "commands": (100, 100)}
OTHER_KEYS = ("tags", "icon", "cover", "cover_fit", "images", "touches")


def load(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def is_text(value, limit):
    return isinstance(value, str) and 0 < len(value.strip()) <= limit


def check_picture(path, problem):
    """Returns the path as seen from the list, which is in the folder above."""
    if not is_text(path, 200) or ".." in path.split("/") or not path.lower().endswith(PICTURE_TYPES):
        problem(f"'{path}' is not a picture inside {LISTINGS_FOLDER}/")
        return None
    full_path = f"{LISTINGS_FOLDER}/{path}"
    if not os.path.isfile(full_path):
        problem(f"{full_path} does not exist")
    elif os.path.getsize(full_path) > MAX_PICTURE_SIZE:
        problem(f"{full_path} is larger than {MAX_PICTURE_SIZE // 1024} KB")
    return full_path


def check_former_urls(extension, problem):
    """Old addresses let SillyTavern recognize copies from before a repository was moved or renamed."""
    urls = extension.get("former_urls", [])
    if not isinstance(urls, list) or len(urls) > 10 or not all(is_text(x, 2000) and x.startswith("https://") for x in urls):
        problem("'former_urls' has to be a list with up to 10 addresses that start with https://")
    elif extension["url"] in urls:
        problem("'former_urls' must not have the current address")


def check_touches(touches, problem):
    if not isinstance(touches, dict):
        return problem("'touches' has to be an object")
    if touches.get("stated_by") not in ("author", "list"):
        problem("'touches.stated_by' has to be 'author' or 'list'")
    if not is_text(touches.get("version"), 50):
        problem("'touches.version' has to be the version the answers are for")
    for key, value in touches.items():
        if key in ("stated_by", "version"):
            continue
        answer = value.get("answer") if isinstance(value, dict) else value
        if key not in QUESTIONS:
            problem(f"'touches.{key}' is not one of: {', '.join(QUESTIONS)}")
        elif answer not in ANSWERS:
            problem(f"'touches.{key}' has to be one of: {', '.join(ANSWERS)}")
        elif isinstance(value, dict) and not is_text(value.get("note"), 500):
            problem(f"'touches.{key}' has an empty or too long note")
        elif answer == "depends" and not isinstance(value, dict):
            problem(f"'touches.{key}' needs a note that says what it depends on")


def check_listing(listing, tags, problem):
    """Returns the listing the way it goes into the list."""
    result = dict(listing)
    for key in listing:
        if key not in TEXTS and key not in LISTS and key not in OTHER_KEYS:
            problem(f"'{key}' is not a known field")
    for key, limit in TEXTS.items():
        if key in listing and not is_text(listing[key], limit):
            problem(f"'{key}' has to be a text with up to {limit} characters")
    for key, (count, limit) in LISTS.items():
        value = listing.get(key, [])
        if not isinstance(value, list) or len(value) > count or not all(is_text(x, limit) for x in value):
            problem(f"'{key}' has to be a list with up to {count} texts of up to {limit} characters")
        elif key == "commands" and not all(x.startswith("/") for x in value):
            problem("'commands' have to start with a slash")
    if "docs" in listing and not str(listing["docs"]).startswith("https://"):
        problem("'docs' has to start with https://")

    used_tags = listing.get("tags", [])
    unknown = [x for x in used_tags if x not in tags] if isinstance(used_tags, list) else [used_tags]
    if unknown:
        problem(f"unknown tags, see {TAGS_FILE}: {unknown}")
    if "icon" in listing and not re.fullmatch(r"fa-[a-z0-9-]{1,47}", str(listing["icon"])):
        problem("'icon' has to be a Font Awesome icon, such as fa-music")

    if "cover" in listing:
        result["cover"] = check_picture(listing["cover"], problem)
    if listing.get("cover_fit", "contain") != "contain":
        problem("'cover_fit' can only be 'contain'")
    if "images" in listing:
        images = listing["images"]
        if not isinstance(images, list) or len(images) > 10 or not all(isinstance(x, dict) and is_text(x.get("caption"), 500) for x in images):
            problem("'images' has to be a list with up to 10 pictures, each with 'src' and 'caption'")
        else:
            result["images"] = [{"src": check_picture(x.get("src"), problem), "caption": x["caption"]} for x in images]
    if "touches" in listing:
        check_touches(listing["touches"], problem)
    return result


def build():
    """Returns the finished list and all problems that were found."""
    problems = []
    tags = load(TAGS_FILE)
    entries = []
    files = {x[:-len(".json")] for x in os.listdir(LISTINGS_FOLDER) if x.endswith(".json")}
    for extension in load(EXTENSIONS_FILE):
        entry = dict(extension)
        check_former_urls(extension, lambda text, name=extension["id"]: problems.append(f"{EXTENSIONS_FILE}, {name}: {text}"))
        if extension["id"] in files:
            files.remove(extension["id"])
            path = f"{LISTINGS_FOLDER}/{extension['id']}.json"
            try:
                listing = load(path)
                if not isinstance(listing, dict):
                    raise ValueError("this is not a JSON object")
                entry.update(check_listing(listing, tags, lambda text, path=path: problems.append(f"{path}: {text}")))
            except ValueError as error:
                problems.append(f"{path}: {error}")
        entries.append(entry)
    problems += [f"{LISTINGS_FOLDER}/{x}.json: there is no extension with this id in {EXTENSIONS_FILE}" for x in sorted(files)]
    return {"name": LIST_NAME, "signals": SIGNALS_PATH, "tags": tags, "extensions": entries}, problems


def main():
    library, problems = build()
    if problems:
        raise SystemExit("\n".join([f"{OUTPUT_FILE} was not written:", *problems]))
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as file:
        json.dump(library, file, indent=2, ensure_ascii=False)
        file.write("\n")
    missing = [x["id"] for x in library["extensions"] if "tags" not in x]
    print(f"{OUTPUT_FILE}: {len(library['extensions'])} extensions, {len(missing)} without a page {missing or ''}")


if __name__ == "__main__":
    main()
