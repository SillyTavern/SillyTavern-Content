# SillyTavern-Content

Official content repository. Use **Browse extensions** and **Download Assets** in the Extensions panel of SillyTavern to download these files into your installation. Older versions have both in "Download Extensions & Assets".

Each listed extension can have a page in the library. See [Extension pages](listings/README.md).

All rights to copyrighted works are reserved by their respective owners. You should gain their permission if you'd like to redistribute these assets outside of SillyTavern's ecosystem. Please refer to the list below.

## Extension submissions

This repository holds the list of endorsed third-party UI extensions. People install them from inside SillyTavern.

An extension does not need to be listed to be shared. Anyone can install it with the link to its repository. The list is a selection, so maintainers can decline an extension that meets every rule.

### What an extension needs

**Useful and working**

1. It does something useful for SillyTavern users, and it is finished. No demos, placeholders or plans.
2. It does not repeat a built-in feature or a listed extension without a clear difference. The pull request names the difference.
3. It works with the latest release of SillyTavern. `minimum_client_version` in `manifest.json` is set when it needs a certain version.
4. It works without a server plugin. An optional plugin may add to it.

**Open and readable**

5. The repository is public and has a libre license (see [Choose a License](https://choosealicense.com/licenses/)). If unsure, AGPLv3 is a good choice.
6. The source code is there in readable form. If a file is bundled or minified, its source and the build steps are in the same repository.
7. Name, description and README are in English. Other languages are welcome in addition.
8. The README says what the extension does, how to install it in SillyTavern with the repository link, and how to use it. If it has an interface, it shows a screenshot.

**Safe and honest**

9. It does not store API keys or passwords in extension settings. Other extensions can read those. Use [`providerRequests`](https://docs.sillytavern.app/for-contributors/provider-integrations/#call-the-api) from SillyTavern 1.20.0 or newer, which keeps the key on the server. If that does not fit, for example for file uploads or WebSocket, ask for the key in each session and do not save it.
10. It does not load or run code from other servers, and does not use `eval` on text from outside.
11. If it sends chats, characters or other data to a service, the README says what is sent, where, and when. It sends nothing before the user has set it up. No hidden tracking.
12. Costs, accounts, and the author's connection to a paid service are stated in the README. Referral links are marked as such.
13. It uses its own names for settings, commands, events and CSS, and does not replace functions of SillyTavern or the browser, such as `fetch`.

**Looked after**

14. Someone maintains it and has an issue tracker open. Listed extensions that are broken, abandoned or no longer follow these rules can be removed.

**Devices on the body**

15. If it controls hardware that acts on the body, the README has a clear warning near the top: what the device does, the risks, what the model can control, and how to stop it at once.

### Provider extensions

Some extensions mainly connect SillyTavern to one online service, for chat, images, voice or anything else. The service has to be publicly available for at least three months, and people who are not connected to it use it with SillyTavern.

Extensions for a **chat provider** also use the [provider API](https://docs.sillytavern.app/for-contributors/provider-integrations/) of SillyTavern 1.20.0 or newer, and do more than **Custom (OpenAI-compatible)** with a URL can do.

A listing is not a recommendation of the service. Most provider extensions are better shared by the provider itself, with a link to the repository.

### How to add an extension

1. Check the rules above.
2. Add one entry at the end of `extensions.json`:
   - `id`: the exact name of the repository. No other entry may use it, even from another author. SillyTavern uses it as the folder name, and to see whether the extension is installed.
   - `type`: always `"extension"`
   - `name`: a readable name
   - `description`: one sentence about what it does. No advertising.
   - `url`: the repository
   - `tool`: `true` if it provides function tools. Leave it out otherwise.

   ```json
   {
       "id": "AwesomeExtension",
       "type": "extension",
       "name": "An Awesome Extension",
       "description": "Adds a button that does something awesome with your chat",
       "url": "https://github.com/AwesomeDev/AwesomeExtension",
       "tool": true
   }
   ```

3. Optional: add a page for the extension library. See [Extension pages](listings/README.md).
4. Run `python generate_index_json.py`. If other entries move in the diff, restore them.
5. Open a pull request to `main` with **one extension**. Change only `extensions.json`, the page of the extension, and the generated files `index.json` and `extension-library.json`.
6. Write in the pull request:
   - what the extension does, and how it differs from what exists
   - who tested it, what they tried, and with which extension version or commit, SillyTavern version and APIs
   - which services it contacts, and whether you are connected to one of them
   - for a provider extension: since when the service is public, and a link that shows other people using it with SillyTavern

If the repository of a listed extension was moved or renamed, change its `url` and add the old address as `"former_urls": ["https://github.com/OldOwner/OldName"]`. SillyTavern uses it to recognize installed copies.

## Artist credits

### BGM

- Deffcolony (<https://soundcloud.com/deffcolony>)
  - cup-of-cohee.ogg
  - deep-under-water-temple.ogg
  - inside-the-water-temple.ogg
  - sunken-water-temple.ogg
- ReXommendation (<https://rexommendation.bandcamp.com/>)
  - energetic_1.ogg
  - finality.ogg
  - sad_ambience_1.ogg
  - sad_ambience_2.ogg
  - solemn_melody.ogg
  - calm-bittersweet.ogg
  - melancholy-bittersweet.ogg
  - solemn-bittersweet.ogg
  - chords-bittersweet.ogg
  - ambient_st_village_12.ogg

### Ambient

- Deffcolony (<https://soundcloud.com/deffcolony>)
  - bedroom-clean.mp3
  - bedroom-cyberpunk.mp3
  - cityscape-medieval-market.mp3
  - cityscape-postapoc.mp3
  - japan-classroom.mp3
  - japan-path-cherry-blossom.mp3
  - japan-university.mp3
  - landscape-autumn-great-tree.mp3
  - landscape-beach-day.mp3
  - landscape-beach-night.mp3
  - landscape-winter-lake-house.mp3

### Blip

- Deffcolony (<https://soundcloud.com/deffcolony>)
  - st_blip_0.ogg
  - st_blip_1.ogg
  - st_blip_2.ogg
