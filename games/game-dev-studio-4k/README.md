# 4K Game Dev Studio

Produced by Jack Orville Rose Jr.

A 3D game maker that runs in the browser and draws at up to 3840 × 2160. Place models, shape the land, lay roads, give objects abilities, write rules without code, press Play, then export.

## What is in it

3,663 models, 54 materials, 62 skies, 55 abilities, 33 rule events and 157 rule actions, 10 ways to play, 12 sample games and 8 ready-made maps. Games can have several levels.

## Colors, textures and variants

Pick any model, character, enemy or vehicle, then change the color or texture of any part, or of the whole thing at once. Save the result as a variant with its own name. Variants show up in the library under My variants, work as enemies in spawners and rules, and go along in every export.

## Blank maps, land and skies

Start with a blank map of any of 40 kinds of ground, from savanna to the Moon: flat, hilly, an island in the sea, or floating in the sky. There are 200 land pieces to build with, five shapes for each kind of ground, and 62 skies with moons, planets, northern lights, nebulas and rainbows. Moons, planets and lights also show in web and Godot exports.

## Songs and sounds

The Sound tab holds everything you hear.

- **Songs:** 78 ready-made songs in 26 moods, a songwriter that makes new ones, and imports from Guitar Pro (gp3, gp4, gp5, gpx, gp), MIDI, Power Tab (ptb), MP3, WAV and OGG.
- **What plays when:** pick a song for the start screen, each level, enemies close by, bosses, the last lap, low health, under water, night, pause, winning and losing. Give any object the ability "Music here" to play a song in an area, or while that enemy is after you. Songs fade into each other and pick up where they left off.
- **Song editor:** a piano roll for MIDI, Guitar Pro and Power Tab songs. Draw, move, stretch and copy notes, set loudness, tempo and beats, and shape the synth of every channel: two sound sources, envelope, filter, vibrato, drive, chorus, echo and hall. It also saves MIDI and WAV files.
- **Sounds:** 214 ready-made sounds and your own imports. Swap any sound of the game, or give an object the ability "Makes a sound" so it is heard from where it stands. Footsteps change with the ground.
- **Rules:** play a sound, play it at an object, keep it going, change the song, play one once, set music volume and speed.

Songs made of notes stay small, because the exported game plays them with the same synth. Songs from files are packed into the export.

## Platform fighter

Give any character the "Platform fighter" ability and the game becomes a fight for up to eight. Damage counts up in percent, and the higher it is, the farther a hit sends you. Shields, dodges, throws, charged hits, ledge hangs, double jumps, platforms you can jump through, lives, teams, nine computer levels, two players on one keyboard or two controllers.

There are 500 moves (50 techniques in 10 styles) and 16 move buttons per fighter, so you can mix your own set. There are 500 fighters in 50 kinds, each with its own name, look, weight, speed and moves. Start from "Platform fighter template" or play "Skybreak Clash".

Player 1: A D to run, W up, S down, Space to jump, J to attack (hold it for a strong hit), K special, L shield, U throw. Player 2: arrows, 0 to jump, 1 attack, 2 special, 3 shield on the number pad, M to throw.

## Kart racing

"New kart race" in the Games window builds a race on any of 50 tracks: pick the track, one of 48 racers, the rivals and the laps. There are 16 karts, and any character in the studio can drive any of them. Hold drift through a bend and let go for a boost, ride in another kart's wind, time the start, and drive through item boxes for one of 50 pickups: seekers, bombs, oil, glue, soap, a black hole, a rocket ride, a giant kart, a bubble shield, a mirror spell and more. The farther back you are, the stronger they get. Rivals use them too.

Everything is an ability you can change ("Kart racer" and "Item box"), and a track is a normal road you can redraw. Start from "Kart racing template" or play the four-race "Pickup Grand Prix".

Keys: W S to go and brake, A D to steer, hold Space to drift, E to use a pickup, S with E to throw it behind you. Controllers work too.

## Level generator

Makes a platform level from a number, by one of 15 methods: a random walk, a rhythm pattern, a spiral tower, a maze, caves grown from dots, rooms cut from a block, tiles that must fit their neighbors, a level bred over 60 generations, and more. Pick the theme, length and difficulty, or roll at random. It measures every jump against what the player can do. The same number always makes the same level.

## Rules

A rule says when something happens and what to do about it. Actions are grouped by subject: the player, objects, enemies, camera and screen, lights and effects, weather, time, sound, counters and switches. Any action can wait a few seconds first, or happen only some of the time.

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
- `rt-core.js`, `rt-world.js`, `rt-game.js`, `rt-game2.js`, `rt-acts.js`: the engine, shared by the studio and every exported game
- `rt-kit.js`, `rt-kit2.js` and up: the models. An exported game carries only the model files it uses
- `starters.js`, `starters2.js`: the eight sample games
- `maps.js`: the eight ready-made maps
- `export.js`, `godot.js`, `godot-files.js`: the exporters, with the Godot scripts and shaders
- `vendor`: three.js and cannon-es, both MIT licensed, with their licences at the top of the file

All models, textures and sounds are made by code in this repository.
