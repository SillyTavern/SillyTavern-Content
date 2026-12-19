# Extension pages

The extension library in SillyTavern shows a page for each listed extension. The name, description and repository come from [`extensions.json`](../extensions.json), everything else from a file in this folder.

A page is optional. Without one, the extension is listed with its name and description only.

## Add or change a page

1. Create `listings/<id>.json`, with the same `id` as in `extensions.json`. Use the example below.
2. Run `python generate_index_json.py`. It checks the page and lists all problems.
3. Commit your page and the new `extension-library.json`.

Extension authors can correct any page of their own extension. Set `stated_by` to `author` after checking the answers.

```json
{
  "tags": ["games", "commands", "function-tools"],
  "icon": "fa-dice",
  "cover": "covers/AwesomeDice.webp",
  "keywords": ["dnd", "d20", "random"],
  "about": "Rolls standard dice or a custom formula. The model can also request rolls.",
  "steps": [
    "Select **Roll Dice** in the wand menu and choose a die, or send `/roll 1d20`."
  ],
  "notes": ["Manual rolls are not sent to the model."],
  "commands": ["/roll"],
  "touches": {
    "stated_by": "author",
    "version": "2.0.0",
    "network": "no",
    "cost": "no",
    "data": { "answer": "yes", "note": "Adds the result to the chat." },
    "tools": { "answer": "depends", "note": "Optional tool for rolling dice." },
    "code": "no",
    "plugin": "no"
  },
  "docs": "https://docs.sillytavern.app/"
}
```

## Fields

Every field is optional. Texts can use `**bold**` and `` `code` ``, and nothing else.

The texts are part of the interface of SillyTavern. Keep them short, neutral and factual. No advertising, and do not address the reader.

| Field | What to write |
| --- | --- |
| `tags` | Keys from [`tags.json`](../tags.json). Two or three for the purpose, and all that apply for the features. |
| `icon` | A free [Font Awesome](https://fontawesome.com/search?o=r&m=free&s=solid) icon. It is shown in the list. |
| `cover` | The main picture, in `listings/covers/`. Preferably a screenshot, about 640 × 360 pixels, as WebP. The limit is 300 KB. Without one, SillyTavern draws a cover with the name. |
| `cover_fit` | `"contain"` if the whole picture has to be visible, for example for a logo. |
| `images` | Up to 10 more pictures, each with `src` and a `caption` that says what it shows. |
| `keywords` | Other words people may search for. |
| `about` | What it does. One to three short sentences. |
| `steps` | The shortest way to use it. Use the button names from the interface. |
| `notes` | Requirements and limits. |
| `commands` | Slash commands that it adds. |
| `docs` | The address of its documentation, if it has more than the README. |
| `touches` | What it does beyond its own settings. See below. |

## The six questions

Users read these answers before they install the extension. Check each answer in the code. Leave out questions with an unknown answer.

| Question | Answer `yes` if it |
| --- | --- |
| `network` | sends anything to a server, or loads anything from one. This includes extra requests to the model that the user is connected to. |
| `cost` | needs a key or an account, or makes requests that can cost money. |
| `data` | changes chats, characters, lorebooks or files. Its own settings do not count. |
| `tools` | gives the model function tools. |
| `code` | runs code that is not part of the extension, such as scripts from a server, from a message or from the user. |
| `plugin` | needs a server plugin. |

Each answer is `"yes"`, `"no"`, or an object with an `answer` and a `note`. Use `"depends"` if it depends on the settings, and explain it in the note. `version` is the version of the extension that you looked at.

SillyTavern does not enforce the answers.

## Tags

[`tags.json`](../tags.json) holds all tags with their colors. Open an issue before adding one. A tag should fit several extensions.

## Use your own list

SillyTavern can load another list instead of this one. The library accepts the address of any file in the format of `extension-library.json`, as well as older files in the format of `index.json`. Pictures have to be on the same server as the list.
