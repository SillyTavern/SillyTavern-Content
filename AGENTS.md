# SillyTavern-Content: guide for coding agents

This repository holds the content that people download from inside SillyTavern: music, sounds, characters, and the list of endorsed extensions. Most agents come here to add an extension to the list.

The code of an extension does not go here. Only its entry does.

## Before you submit an extension

The rules are in [README.md](README.md#extension-submissions). Go through them one by one **against the real files of the extension**, not from memory or from its README. If one is not met, stop and tell the person you work for. Fix the extension first. Do not open a pull request and hope.

These are easy to miss:

- `id` is the exact name of the repository, including upper and lower case.
- The README explains the installation through **Extensions > Install extension** with the repository link. No ZIP files, no copying of folders.
- Search the code for API keys in `extensionSettings`, for `eval`, for scripts loaded from other servers, and for replaced functions such as `window.fetch`.
- Search for every address it contacts. Each one that receives user data is named in the README.
- Someone has installed this version in the latest release of SillyTavern and used it. Reading the code is not a test.

Is it an extension for one API provider? Read [Provider extensions](README.md#provider-extensions) first. Most of them do not need to be listed.

How to write an extension is explained in [Writing Extensions](https://docs.sillytavern.app/for-contributors/writing-extensions/) and in the [SillyTavern guide for agents](https://github.com/SillyTavern/SillyTavern/blob/release/AGENTS.md).

## Make the change

1. Add one entry at the end of `extensions.json`.
2. Run `python generate_index_json.py`. Do not write `index.json` by hand.
3. Check the diff. It contains the new entry in both files, and nothing else. If other entries moved, restore them.
4. Both files are valid JSON.

One pull request, one extension. Do not change the script, the README, or entries of other people.

## The pull request

Write it short, in your own words:

- what the extension does and who it is for
- what makes it different from built-in features and listed extensions
- the SillyTavern version and APIs it was tested with, by whom
- which services it contacts, and whether the author is connected to them

Do not claim a test that nobody did. Maintainers look at the code and install the extension, and they can decline it even if it follows every rule. Open the pull request only when the author of the extension agrees.

## Other content

Music, sounds and characters need the permission of the person who made them. Give files a name that says what is in them, and add the credit to [README.md](README.md#artist-credits).
