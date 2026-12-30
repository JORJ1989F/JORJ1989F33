# JORJ1989F33: Green Hill Beta

**Green Hill Beta**. Live off grid in a ten-by-ten log cabin with a dog named Tick, through four seasons and two valleys. The same game as Green Hill, with a rebuilt look: new water, ground, forest floor, trees, weathered wood and soft shadows. It starts in a small window drawn at 4K with effects off; Settings changes the size and the detail.

Part of [J@ck's Projects](https://jorj1989f.github.io/JORJ1989F10/).

This is the home of Green Hill Beta from version 0.11 on. It was copied from [JORJ1989F23](https://github.com/JORJ1989F/JORJ1989F23), which still holds the same version. Saved games are shared between the two addresses, so nothing is lost by changing over.

| Title | Folder | First version |
| --- | --- | --- |
| Green Hill Beta | `games/lodgepole-beta/` | [Green Hill](https://jorj1989f.github.io/JORJ1989F11/games/lodgepole/) |

## Turn the site on

1. Open **Settings**, then **Pages** in this repository.
2. Under **Branch**, choose **main** and **/ (root)**, then **Save**.
3. After a few minutes it is at https://jorj1989f.github.io/JORJ1989F33/games/lodgepole-beta/

The game's folder has a `LICENSES.txt` for the pictures, models, letters and code it uses, and `REMASTER.md` with notes on how it was made.

## Also here: 4K Game Dev Studio 3D

A 3D game maker that runs in the browser, in `games/game-dev-studio-4k/`. It is separate from Green Hill Beta and shares nothing with it.

Open it at https://jorj1989f.github.io/JORJ1989F33/games/game-dev-studio-4k/

Produced by Jack Orville Rose Jr

## The play box, 4K and the F10 menu

Every game page here loads `games/shared/screen.js` first. It starts the game in a box half as wide and half as high as the screen, sets the picture to 4K detail (full screen is 3840 x 2160, the box is its share of that), and lowers the detail by itself if a game runs slow. Phones and tablets fill the screen and keep the game's own detail.

**Big picture** (fills the window) and **Full screen** are buttons under the box, in the top right corner when there is no box, and Alt+Enter works everywhere. A game with its own box tells `screen.js` about it through `window.Box` (`set()` with either `third` or `mode`).

Press F10, or the button under the box, for the options menu (`games/shared/options.js`): more than 200 settings that work in every game. They cover game speed (slow motion to 8x, pause, frame by frame), shaders and filters (2x to 12x upscaling, SuperEagle, 2xSaI, xBR, CRT screens, palettes, art styles; `games/shared/shaders.js`), world mods for 3D games, sound, key and controller remapping, turbo, on-screen readouts, pictures, video recording and presets. Everything starts as the game was made.

Save states are in the same menu: they keep the game's saved progress in slots in your browser, and can be exported to a file and imported again, for one game or for all of them. Loading one restarts the game from that progress.

Adding a game: put `<script src="../shared/screen.js" data-game="folder-name"></script>` straight after `<head>`.
