# 4K Game Dev Studio

Produced by Jack Orville Rose Jr.

A 3D game maker that runs in the browser and draws at up to 3840 × 2160. Place models, shape the land, lay roads, give objects abilities, write rules without code, press Play, then export.

## What is in it

2,942 models, 54 materials, 12 skies, 49 abilities, 27 rule events and 24 rule actions, 10 ways to play, 8 sample games and 8 ready-made maps. Games can have several levels.

## Colors, textures and variants

Pick any model, character, enemy or vehicle, then change the color or texture of any part, or of the whole thing at once. Save the result as a variant with its own name. Variants show up in the library under My variants, work as enemies in spawners and rules, and go along in every export.

## Controllers

Xbox, PlayStation and most other controllers work in every game, in the menus and in the studio view, and in web, web app and Godot exports. Press any button to wake it up. The full list is under the ? button. Library panels and dialogs still need a mouse or touch.

## Run it

Open `index.html` from a web address. GitHub Pages works: in the repository choose Settings, Pages, Deploy from a branch, `main`, `/ (root)`.

To try it on your own computer, run `python3 -m http.server` in this folder and open `http://localhost:8000`. Opening the file straight from a folder does not work for exports, because browsers block reading the engine files that way.

## What it exports

| Export | What you get |
| --- | --- |
| Web page | One HTML file with the whole game inside |
| Web app | A zip with models, textures, code, icons and offline play |
| Godot project | A zip for Godot 4.3 or newer with a scene, models and GDScript |
| 3D models | GLB, or OBJ with textures |
| 4K picture | 3840 × 2160 PNG, and 8K where the graphics card allows it |
| Project file | JSON you can open again in the studio |

## Files

- `editor.js`, `studio.css`: the studio itself
- `rt-core.js`, `rt-world.js`, `rt-game.js`, `rt-game2.js`: the engine, shared by the studio and every exported game
- `rt-kit.js`, `rt-kit2.js` and up: the models. An exported game carries only the model files it uses
- `starters.js`, `starters2.js`: the eight sample games
- `maps.js`: the eight ready-made maps
- `export.js`, `godot.js`, `godot-files.js`: the exporters, with the Godot scripts and shaders
- `vendor`: three.js and cannon-es, both MIT licensed, with their licences at the top of the file

All models, textures and sounds are made by code in this repository.
