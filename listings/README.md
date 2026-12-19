# Extension pages

The extension library in SillyTavern shows a page for each extension on the list. The name, the description and the repository come from [`extensions.json`](../extensions.json). Everything else on the page comes from a file in this folder.

A page is optional. Without one, the extension is listed with its name and description only. With one, people find it through tags and search, see what it looks like, and know what it does before they install it.

## Add or change a page

1. Create `listings/<id>.json`, with the same `id` as in `extensions.json`. Use the example below.
2. Run `python generate_index_json.py`. It checks the page and tells you what is wrong.
3. Commit your page and the new `extension-library.json`.

You wrote the extension, and we wrote the page? Please correct it. Nobody knows your extension better than you. Set `stated_by` to `author` when you have checked the answers.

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

The texts are part of the interface of SillyTavern. Write them short, neutral and factual: say what the extension does, without advertising and without talking to the reader.

| Field | What to write |
| --- | --- |
| `tags` | Keys from [`tags.json`](../tags.json). Two or three for what it is for, and all that fit for what it adds or uses. |
| `icon` | A free [Font Awesome](https://fontawesome.com/search?o=r&m=free&s=solid) icon. It is shown in the list. |
| `cover` | The main picture, in `listings/covers/`. A screenshot of the extension at work is best. Around 640 × 360 pixels as WebP is enough. The limit is 300 KB. Without one, SillyTavern draws a cover with the name. |
| `cover_fit` | `"contain"` if the whole picture has to be visible, for example for a logo. |
| `images` | Up to 10 more pictures, each with `src` and a `caption` that says what it shows. |
| `keywords` | Other words people may search for. |
| `about` | What it does. One to three short sentences. |
| `steps` | The shortest way to use it. Use the names of the buttons as they are on the screen. |
| `notes` | Requirements and limits. |
| `commands` | Slash commands that it adds. |
| `docs` | The address of its documentation, if it has more than the README. |
| `touches` | What it does beyond its own settings. See below. |

## The six questions

People read these answers right before they install. Answer them from the code, not from memory. If you do not know an answer, leave the question out. SillyTavern then shows that it is not known, which is better than a wrong answer.

| Question | Answer `yes` if it |
| --- | --- |
| `network` | sends anything to a server, or loads anything from one. This includes extra requests to the model that the user is connected to. |
| `cost` | needs a key or an account, or makes requests that can cost money. |
| `data` | changes chats, characters, lorebooks or files. Its own settings do not count. |
| `tools` | gives the model function tools. |
| `code` | runs code that is not part of the extension, such as scripts from a server, from a message or from the user. |
| `plugin` | needs a server plugin. |

Each answer is `"yes"`, `"no"`, or an object with an `answer` and a `note`. Use `"depends"` if it is up to the settings, and say in the note on what. `version` is the version of the extension that you looked at.

The answers are information, not a permission. SillyTavern does not enforce them.

## Tags

[`tags.json`](../tags.json) holds all tags with their colors. Please ask before you add one. A tag is useful when many extensions share it.

## Use your own list

SillyTavern can load another list instead of this one. The library accepts the address of any file in the format of `extension-library.json`, as well as older files in the format of `index.json`. Pictures have to be on the same server as the list.
