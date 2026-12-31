# Green Hill Beta 0.12: notes

Produced by Jack Orville Rose Jr

Started from Green Hill 5.1 (`JORJ1989F11/games/lodgepole`) and kept level with it up to 6.0, the full year. The original is never changed. This version has its own folder and its own save names (`lodgepole-beta.v1`, `lodgepole-beta.set`).

## What is new
- Water: waves that follow the wind on the lakes, creeks in three sizes of ripple, foam only where water is fast (`world.js`)
- Ground: stones and soil with relief on High and Ultra (`world.js`)
- Forest floor: ferns, moss, leaves, needles, clover, sedge, dropped branches, dry stalks in snow (`under.js`)
- Trees: roots, dead lower limbs, fuller crowns, lichen and moss on bark (`flora.js`)
- Surfaces: worn edges, rain streaks, dust, mud, moss, rust, weave; boards with real edges (`detail.js`)
- Shadows that are sharp at the foot and softer farther off (`engine.js`)
- Things people left behind in all 44 places. Nothing there blocks the way or can be picked up (`dress.js`)
- Coats on the animals, light through the skin of the hill people (`animals.js`, `folk.js`)
- `quality.js` says what each level turns on

## Second pass: realism
- Rock breaks along flat faces, with cracks, lichen and a wet foot by the water (`flora.js`)
- Falling water in threads, glass at the lip, white lower down (`cascade.js`)
- Light that comes off the ground and onto walls and animals, on High and Ultra (`light.js`)
- Creeks and lakes clearer and calmer, green water where it was too blue (`world.js`)
- Faded, rusted paint and dirty glass on cars and the bus (`detail.js`)
- Natural grass, needles, earth and low sun; clouds with clean edges (`climate.js`, `gfx.js`)

## The demo
- `demo.js`: "Watch the demo" on the title screen, or add `?demo` to the address. About fifteen minutes, twelve parts, spoken by the narrator with captions. The game plays itself; nothing is recorded, and it cannot touch a saved game

## Starting up
- `warm.js`: each graphics program is built once instead of twice, what the title screen needs comes first, and the bar counts them
- A start that does not finish makes the next one begin a detail level lower. Picking a level in Settings clears that
- The level picked now also decides which shaders are made, so Low and Medium are lighter than before

## Fixed here, still in the original
- `main.js`: the sky was made after the programs that depend on it, so every program was built twice and the page froze while it happened.
- `main.js`: when a browser will not capture the mouse, `G.edge` was used both for the pointer's place and for how sharp a tool is. That stopped the game (the same crash was seen when testing the original 6.0). The pointer's place is now `G.rimXY`.

## Checked
On a computer with no graphics card, by script, at the Low level: a new full-year game, walking, twelve menus, save and continue, all 44 places, 24 kinds of season and weather, and the cave (in with a light, walk, out again). No errors and no missing files, and the original's save was left alone. High was looked at in pictures.

## Not done
Graphics chooser, new menus, the long settings lists, controller remapping, new touch layout, soundtrack. The game was not played from start to credits, and frame rate was not measured.


## Added on the evening of December 26, 2026

- **The demo** plays straight through with nothing to press, keeps real time on a slow computer and never waits for a voice (`js/demo.js`).
- **See the story** (`js/tell.js`): the whole story from the washout to the green hill, about 50 minutes, with every memory, every tape, the radio, the Hollow, the mare on the ice and all the endings. `?story=4k` opens it at Ultra detail and 3840 by 2160 without changing saved settings.
- **Animals** (`js/wildlife.js`): moose, caribou, red squirrel, chipmunk, deer mouse, packrat, hedgehog, possum, porcupine, otter, marten, marmot, and a sick raccoon, hare and dog whose bites turn to fever if they are not dressed inside a day. Snares and deadfalls take the small ones, and bait helps.
- **Snakes, lizards, fish, hornets**: ten more snakes (two of them venomous), five lizards, ten more fish, bald-faced hornets.
- **Weather with a plan** (`js/plan.js`): a pressure wave decides the weather for the whole year from one number per game. The barometer reads the wave, the thermometer reads the air, and the **almanac** (`js/almanac.js`) reads the plan: checked over 200 days, all 4,800 hours matched.
- **Big snows** (`js/snowin.js`): up to three a winter. Snow loads the roof in four parts, drifts against the door, and can bring the roof in. Shovel it off.
- **The thing that follows you at night** (`js/stalker.js`): heard, never seen, only its shadow. It never touches you. It can be switched off in Settings.


## 0.10, December 28, 2026: steadier, quicker to start, and a facelift

### The play window
- The game, the title and every menu now sit inside one box. It starts at **one third of the screen**, set to **4K**, with **effects off**. A small window drawn at 4K is the sharpest picture for the least work.
- Settings has **Play window**: one third, half, two thirds, or fill the browser. A click on the dark mat round the window fills the browser. Full screen always fills the screen. On a phone or tablet the window always fills the screen.
- Everything is measured from the box, not the browser window (`cqw`, `cqh`, `@container box` in `index.html`; `boxW`, `boxH` in `main.js` and `demo.js`). The script at the top of `index.html` owns the box.
- These starting settings are applied once to a browser that had older settings. After that, whatever is picked in Settings stays.

### Effects off
- A new detail level below Low (`engine.js`, `quality.js`, `gfx.js`): no glow, sun rays, film grain, dark corners or local contrast, and the shared "stand out" outlines are off. Exposure, colour and sharpening stay, because the picture needs them. Low, Medium, High and Ultra are as they were.

### Starting up
- The shape of the ground is worked out once and kept in the browser (`keep.js`, `world.js`). 400 spots are checked against the code on every start; one wrong and it is worked out again.
- Looking up a place by name was a search through a list, done millions of times while the ground was shaped. It is a direct lookup now (`sites.js`).
- On the test computer (no graphics card) a first start is about the same as before, 22 to 26 seconds, and a second start takes about 17. A computer with a graphics card will differ.

### Steadier
- **Saves.** The save before the current one is kept as a spare every few minutes. A save that does not read back whole is never offered: the spare is used, and if neither opens, the save is set aside (`lodgepole-beta.v1.bad`), not deleted, and the title screen says so. Before, a damaged save left Continue doing nothing.
- A game with a broken position, health or clock is not written over a good save. If storage is full, the spare is given up so the save itself fits.
- **Frames.** One frame that fails is logged and skipped. If frames keep failing for three seconds, saving stops, the player is told and offered a reload. Saving comes back only after the game has run clean again.
- **Settings.** A setting saved with a wrong value goes back to its usual value instead of stopping the start.
- **Graphics card lost.** The message has a Reload button, and the page reloads itself if the card comes back.
- A start that fails shows a Reload button.

### Facelift
- One idea on every screen: the **trail blaze**, the block of paint on a tree that says "this way". It marks the menu item you are on, the open tab, the selected choice, the loading bar, notes from the game and key prompts.
- Square-cornered cards with a thin outline, a quieter Close button, outlined second buttons, numbers that do not jiggle, thin scroll bars.
- In a small window everything is a size down and the title menu goes to two columns, so nothing is cut off at 640 by 360. The health bars step out of the way while a menu is open.
- No feature, shortcut or saved game was removed.

### Checked
By script, on a computer with no graphics card: a first start with no settings on a 1920 by 1080 screen (window 640 by 360, 3840 by 2160 set, effects off); title, Settings, Controls, About, New game and 18 in-game menus at 640 by 360 with nothing out of reach; walking; save and continue; four restarts with nothing piling up; free roam in four seasons and five kinds of weather; the demo starting; all four window sizes; a mouse click landing on the right button in the offset window; six kinds of damaged save; a full storage; a fault in every frame; a lost graphics card.

### Not checked
Frame rate on a real graphics card, and whether 4K in a small window is smooth on it. Mouse capture and full screen in a real browser. Firefox and Safari. A controller. Phones. Sound. A long play session. The story film.


## 0.11, December 29, 2026: a second pass on the look

### The picture with effects off
- "Effects off" now shows more of the scene itself: about half as much grass again, fuller trees at a distance, thicker fur on the animals, and shadows with finer detail and soft edges (`engine.js`, `quality.js`). Nothing is laid over the picture; glow, rays, grain and the rest stay off.
- Flowers and ground cover stay at Low's amount, and the shadow map stays at 2000 so it is redrawn every other frame. A frame is about 4.8 million triangles and 420 draw calls, against 4.95 million and 472 in 0.10.

### Screens
- The cabin at first light (`art/load.jpg`, a picture taken from the game at High) sits behind the loading screen. The same picture, out of focus and dark, fills the screen round the small play window in place of flat black.
- Health, warmth and the other bars, the clock and the compass have a dark edge so they read over snow and bright sky.
- The Body screen has thicker bars with larger numbers; a low bar turns its label and number red as well as the bar.
- Journal and calendar pages have a little light at the top and shade at the bottom instead of one flat colour.
- Buttons that cannot be used yet are an outline, not a grey block.
- Cards leave room at the bottom for the credit line, which was covering the last row.

### Speed test
Done by counting what a frame draws and by timing the code, because the test computer has no graphics card and cannot give a true frame rate.
- **Where a frame goes.** The game's own code takes about 4 milliseconds a frame; the rest is the graphics card. Of 4.8 million triangles, plants are about half (grass, flowers, ground cover, undergrowth), trees 0.8 million, shadows 0.5 million, the land 0.4 million.
- **A first pass at a fuller scene cost 54% more triangles** (7.6 million). It was cut back to the mix above, which is lighter than 0.10.
- **Behind a menu** the game is stopped, so the world is now drawn 30 times a second instead of every frame (`main.js`). The menu itself is not slowed.
- **Leaks.** Two laps round six places far apart, opening four menus at each: memory held at 776 to 779 MB, objects in the scene at about 2,700, page elements at 233. Shapes kept by the graphics card rose from 911 to about 1,900 on the first lap and stopped rising on the second, so that is a store that fills, not a leak.
- **Loops.** One frame loop, no timers of its own. Two shared timers (picture grading every 1.5 seconds, controller rumble) both stand down when not needed.
- **Found and left alone.** The game holds about 780 MB of memory on any setting. That is too much for many phones and is the next thing worth doing. The first time new things come into view there is a pause while their shaders are built; the game already builds the rest two seconds after play starts.

### Checked
Start, title, 22 menus at 640 by 360 with nothing out of reach, walking and sprinting, save and continue. The loading screen and the mat on a 1920 by 1080 screen. A click on the mat. The leak run above.

### Not checked
The frame rate on a real graphics card. Everything else in the 0.10 list.

### Fixed on December 29: the story film's place shots
- 0.10 broke the camera in the 33 shots of "See the story" that look at a place (the truck, the road, Harrow, the Hollow and others): the picture stayed wherever the last shot left it. The change that made sizes follow the play window had also renamed one camera value in `demo.js`. It is put back, and `demo.js` now differs from the 0.9 file only in its sizes.

## 0.12, December 29, 2026: a bigger starting window

- The game now starts in a window 42% of the screen's width and height, up from a third: about 60% more area. A browser that was on one third moves to the new size once. Settings still has one third, half, two thirds and fill the browser.
- It costs nothing to draw. At 4K the picture is 3840 pixels wide whatever the window's size. Timed at 1080p on the test computer, both sizes took about 3 seconds a frame (no graphics card).
- Checked: title, 22 menus and play in the new window on 1920 by 1080 and 2560 by 1440 screens, with nothing out of reach. Not checked: the frame rate on a real graphics card.

## 0.13, December 30, 2026: a new script, two weeks without Tick, and survival horror

### The story
- **Rewritten from the first line to the credits** so that it no longer tells you the ending as it goes: the opening, diary, letters, both voices on the radio, the tapes, every memory, the hunt, the four endings and what is left on the porch. The old early hints are gone (the stones Tick lay beside, the single line of tracks, the bowl nobody ate from, jokes about how tall you are). What clues there are have an everyday reading or a wrong one.
- **Tick is gone for at least fourteen days** (`js/fortnight.js`, `js/tale.js`). One find a day opens on its own day; the den stays empty until the fourteenth night has passed. There are fourteen finds, fourteen mornings and fourteen nights. A save made in the middle of the old hunt carries on at the same point of the longer trail.
- **More of it.** Five more memories (ten before the end, each in a room the game already had), nine more radio talks, a second voice on channel nine, 48 papers to find (`js/papers.js`), and two more chapters in "See the story", which is now 13 chapters.
- The rest of the game's notes were loosened to match: 378 lines, and the first line at every place, were redone.

### Survival horror (`js/dark.js`)
- **Nerve** is a new bar. It wears down in the dark and near whatever is out there, and comes back by a fire, a light, or the dog. Low nerve closes the picture in, and at nothing you black out and lose some hours.
- **Hide** under the bed, in a root cellar if you dig one, or outdoors by crouching still against a tree with no light on you. If your nerve is gone you may make a noise.
- **The door and window.** The chair goes under the handle each night. A blanket or a shutter keeps your light in.
- **The man with the lamp.** The hill people keep away from light. He looks for it.
- Every night Tick is gone has its own event, and they go on, less often, afterward. Going to bed does not skip them.
- The lantern burns fuel about a third faster.

### Things to do (`js/chores.js`)
- 115 odd jobs: 30 about the cabin, on a page in the journal, and 85 out at the places, each with something on the ground to use. Eleven more hidden cameras to pull down. Before this there were about 70 things to use at the places.

### Other changes
- The shortest year is 32 days instead of 16, because two weeks of it are spoken for.

### Checked
Taking Tick and getting him back, played at speed: taken on night 3, back 14.4 days later, and not before. All fourteen nights, with a wedged door, an open one and out in the yard. Every odd job, paper and camera used once. The last lamp night. The ending from the porch to the hill. Saves from 0.12 at six points of the story. The whole of "See the story" without drawing it. Nineteen menus at 640 by 360, saving and continuing.

### Not checked
A long play session by a person, how hard the nights feel, sound, a controller, phones, Firefox and Safari, and the frame rate on a real graphics card.

## 0.14: realism, pass 1 of 6: light
- Light from a fire, stove or lamp now comes back off the boards and the earth, so things turned away from it are dim and not black (`uBp`, `uBc` in `gfx.js`, filled in `engine.js`)
- Sunlight comes back up off the ground onto walls, bellies and the undersides of branches (`uSb`)
- The hand lamp, torch and campfires reach as far as real ones, and firelight reads as warm and not as red
- Rain and heavy cloud take the sun away: grey light, no orange clouds in the rain (`climate.js`)
- Night picture opens up a little more, the way eyes do; snow glares less
- Costs 2 to 3% of drawing time with effects off, against 0.13 in the same views

## 0.15: realism, pass 2 of 6: ground
- Meadows: three quarters more blades of grass for about the same number of triangles (fewer bends per blade, more blades per tuft, `flora.js`). Thin grass on gravel and under trees is no longer black at the foot
- Between the blades there are old stalks lying across each other, darker where the grass stands thick (`world.js`)
- Forest floor: needles and litter close up, darker earth. Paths: pebbles and grit
- Rain: earth goes dark, water stands only in the low places and mirrors the sky there
- A dark wet band along the edge of the lake

## 0.16: realism, pass 3 of 6: trees
- Boughs have gaps and ragged ends, so sky shows through a crown and no bough is one solid shape. Needles vary light and dark, new growth is paler at the tips, and old needles brown deep inside (`RAG`, `leafF` in `flora.js`)
- Trees of one kind are broad or narrow and greener or duller from one to the next, near and far
- Far forest and hills are grey-blue and not bright blue (`fogIt` in `gfx.js`)

## 0.17: realism, pass 4 of 6: water and weather
- Lakes: calmer waves that no longer line up into tiles, and the far shore, the mountains and the sky lie soft on the water even with effects off (`world.js`)
- Rain: finer, more of it, with splashes on the ground and rings in the puddles (`fx.js`, `world.js`)
- Snow and rain skies are grey and not brown, with no sun showing through; a snowy day is bright
- Clouds: a sharper map for the same work each frame, and frayed edges (`gfx.js`)

## 0.18: the narrator's voice
- The story has a proper narrator. The film, the tour, the opening, and the cards, papers, signs, tapes, radio and memories are read by a recorded voice: about 1,250 lines in `voice/clips/` (Supertonic 3, voice 9; Wren is voice 2, the man on the radio voice 8)
- `speak.js` finds the recording for a line by its words, so a line that is changed needs recording again. A line with no recording stays silent on a card, and in the film falls back to the browser's voice
- Settings: "Read the story aloud" (on), and "Speak lines that aren't recorded" (off), which loads the whole speech model once and speaks them live in a worker (`voice/worker.js`, ONNX Runtime Web)
- Radio voices sound like a radio. Closing a card stops the voice
- Needles cost half as many lookups, so close forest draws as fast as in 0.13

## 0.19: realism, pass 5 of 6: people and animals
- Hill people wear hide shirts and leggings with seams, folds, grime and worn hems, in place of cloth full of hard-edged holes (`folk.js`)
- Fur is finer, with locks and soft shading, and no longer sparkles like static at a few steps away; the same for every animal in the woods (`animals.js`)

## 0.20: realism, pass 6 of 6: cabin and lens
- Room corners, the foot of the walls, the rafters and the grooves between logs hold less light, even with effects off (`gfx.js`)
- Fine grain on wood, cloth, metal and stone close up, at every level (`detail.js`)
- Window glass has smears and dust, and turns into a mirror at a slant (`cabin.js`)
- Final colour: strong reds and blues roll off the way film does, and no longer look like plastic. Curtains and peppers are a real red (`yard.js`)

## 0.21: the hundred
- The hill people are a hundred different people. Each has a body, a face, clothes and things to carry that nobody else has, a name, a number and a way of standing and walking (`cast.js`, `mdl/kin/`). The four shared bodies are gone from play; Wren and the man with the lamp keep theirs
- They are a cult, and what they do is count. In 1913, in the dark after the road was blown, Mrs. Teague read the numbers off the mine's tally board until it got light, and nobody was lost. They have done it every night since (`cult.js`)
- **The count**: at dusk in the street at Harrow, all of them, ten shifts of ten, facing the church. A light stops it, a blow breaks it up, and there's a space on the end of the back row
- **The line**: some nights from the fourth on, a dozen of them walk past the cabin one behind the other, humming
- **The vigil**: after dark round the fire in the Hollow
- Somebody you kill stays dead, and nobody puts a hand up for that number. Saves from 0.20 and before load as they are, with all hundred alive
- The tally board in the church, the open ring over its door and behind the Mother's seat, four papers, and a page in the journal with everybody's picture
- Title screen: "Meet the hundred" lines them all up to walk around among. The same is in free roam, under season, time and weather
- Nobody's file is fetched until they are about to be seen. With two of the old bodies gone, starting the game loads 740 KB less than 0.20
- With "hill people" off, none of it is there and nothing is fetched
- `tools/kin/` holds the scripts that made the bodies

## 0.22: working with your hands
- Everything that takes time is something you do, with a motion, a sound and a beat (`js/hands.js`): 115 odd jobs and the digging, cutting, hauling, scrubbing, cranking and searching at every place. You hold the axe, knife or shovel if you have one; if not, both hands do it
- A ring closes on the key as each stroke lands. Tap with it and the work goes faster and comes out better: more spirits, more practice and something extra to take home. Leave it alone and the job takes as long as it always did
- Jobs that take hours show the hours: the sun moves while you work
- The journal remembers how well you have done each job
- Do every job at a place and it is yours. Go by once a day and it does something for you
- Tick digs next to you when you dig, and lies down when you sit. Now and then he finds something
- Cabin jobs from the journal are done with your hands too, not in the blink of a menu
- Fixed: if you went to Station 9 before Tick was home, Wren talked on the radio as if she were still at her desk. Now she says where she is

## 0.23: chopping, cooking, fishing, darts
- **Splitting logs** runs on: press again as each log comes apart and the swing gets quicker. Three clean in a row and every log gives one more. The halves fly off and land in the yard
- **Felling**: hit the same cut and each swing goes twice as deep (5 swings where it took 8). The tree starts to creak before it goes
- **Cooking**: turn the meat when it browns, and take food off when it is just right. It does you more good and it lifts your spirits. Leave it and it is only food
- **Fishing**: strike fast when he bites and he starts tired. Turn away from where he is running and he tires faster. A fish near the top of its kind gets its name put up
- **Darts** at the roadhouse are three real throws, with a score and a best

## 0.24: what you leave behind
- Finished jobs can be seen (`js/results.js`): the cans hang on the garden fence, the new shelf goes up and fills with what you whittle, the map you draw is on the wall, the wash is on the line that day, and your biggest fish get a board over the window
- Every place you look after has a post with a dog's paw on it and a jar with a candle, which burns at night
- Checked: all 115 jobs done from start to finish by script, a save made and loaded, a save from before 0.22 loaded, the first nights of the story, pictures at Low, High and effects off. A frame takes as long as it did in 0.21.1
- Not checked: a real controller or phone, how the beat feels in the hand, and a full play-through

## 0.25 Glitch pass, part one

Every person on the hill, every animal, and every place was photographed and looked at, and every place was scanned by script for floating, buried and doubled-up pieces. Fixed so far:

- **Checkerboard trees.** Trees changing between near and far versions were drawn half and half over a 6 to 14 meter band, so a whole ring of them showed as a checkerboard. The band is now about a meter and a half.
- **Mirror ground** in the quarry, the stone forest and the kettles. The ground shader divided by almost nothing there, which left it wet-smooth and tilted, so clouds, rainbows and the sun showed up in dry gravel.
- **Mine and bear den.** The brown blob behind the rocks is now a real bank of the same ground, with stones, stalks and slopes you can walk on. Same for the root cellar.
- **Chimneys, the well, the forge** used chalk-white floating stones. They're rock now, with something solid behind them.
- **The hotel** had a bed inside the piano. The bed moved.
- **Floating things** put down: driftwood under the rope bridge, the duck blind bench, picnic benches, bar shelves, the kettles boardwalk, barn stalls, coal under the chute, loose stones at the cave mouths. Stairs have sides. The telescope has a mount.
- **Flickering surfaces** at the runoff shack and the observatory door.

## 0.26 Twenty traps, and the rest of the glitch fixes

- **Twenty more traps** (`js/traps.js`), in the notebook under Build, next to the deadfall and the steel trap: flat-stone trap, squirrel pole, hollow-log trap, box trap, wire cage, cubby set, mouse bucket, stick pyramid, basket and cord, spring pole, foot loop, drag snare, covered pit, staked pit, drop net, swinging log, bear deadfall, fence and pen, bank set, fish corral.
- Each one has its own animals, its own bait and its own place to go. Squirrel poles want trees, the bank set wants the water's edge, the fish corral wants shallow creek, pits want a shovel.
- What you caught is really in there. Live traps let you take it or let it go. A foot loop holds something angry. A drag snare gets dragged off and you follow the marks. The basket only works if you're holding the cord.
- Hill people can walk into seven of them, and you can walk into six. Crouch to go around your own.
- The notebook counts how many kinds have paid off, with something at 5, 10 and 20.
- **More glitch fixes:** the runoff ponds had zigzag shorelines, the sawdust at the mill looked like boulders.
- Tested by script: all twenty built, baited, sprung, emptied, reset, saved and loaded; an animal, a hill person and the player walked into every one that can take them.
- Not tested: a full play-through, a phone, a real controller.
