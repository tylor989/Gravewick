# Gravewick

A first- or third-person 3D wave-survival game in one HTML file. You are the last wizard inside: hold the windows, spend essence on spells and doors, and see how many rounds you last. There are three maps, the Abbey, Winterhold and the Cinderworks, each with a boss at round 15. There is also the Arena: no rounds, just you against Abaddon, a horned, tentacled devil who fights in three stages. Pick one of three sets of spells and go down. Stone pillars stop his fire until they break, and his heart is open to hits after he breathes fire or charges into stone.

## Play

Open `index.html` in a browser. It needs an internet connection the first time, to load Three.js r128 from a CDN. It works with keyboard and mouse, touch, or a game controller.

Upgrades and saved runs are kept in the browser. Syncing them to an account only works when the game runs as a Claude artifact.

## Build

`index.html` is generated, so don't edit it by hand: the next build overwrites it. It is made from `v9.html` plus a series of scripts in `w/`, each replacing exact pieces of text.

    bash w/build.sh

| Script | Adds |
| --- | --- |
| `a.py` | Floor heights and Winterhold's layout |
| `b.py` | Winterhold's look |
| `c.py` | Winterhold's creatures, king, blizzard and spells |
| `d.py` | Funeral bell, Abbey-only spells, well, runestones and smithy |
| `e.py` | Abbey bell tower, long stair and crypt |
| `f.py` | Gargoyles, wraiths and the stronger great bell |
| `g.py` | Tips and banners moved out of the way on touch screens |
| `h.py` | Relics: a choice of three every third round |
| `i.py` | How enemies die, spell balance, the map, tips off the crosshair |
| `j.py` | The power each spell gains at the altar, and hounds in packs |
| `k.py` | Turning blows aside, the staff strike and its forged blades, enemies reeling when hit |
| `l.py` | The dead remade: anatomy, skin, cloth and blood, bending spines, moving jaws, wounds, and a faster sculptor |
| `m.py` | Sound remade, using `w/sound.js`: every voice, blow and spell synthesised, with echo and distance |
| `n.py` | Polish: stone, fur and the wraith's face, quick loading, no stall when an enemy first appears, near sounds first |
| `o.py` | Polish: the same picture for less work on phones, and easing the resolution back only when it helps |
| `p.py` | Horror: the question on the opening screen, the dark, the dead that move when you look away, the scares |
| `q.py` | Horror, second pass: louder scares, a darker Winterhold, fairer lines of sight, better timing |
| `r.py` | Horror: the dark settles on a room you stay in and weakens you, and your light flares when you move on |
| `s.py` | Horror: blood, severed limbs, bodies that lie where they fall, rooms stained before you arrive |
| `t.py` | Horror, from watching real rounds: dark while you fight, room names clear of tips, bosses that bleed and fall |
| `u.py` | Horror: legs come off and they crawl, bodies that get back up, the dead already lying there, four new scares, heavier gore |
| `v.py` | Horror: stays dark close to walls, and a proper death scene (they feed on you; tap to skip) |
| `w.py` | A clear view on a phone (prompts along the bottom edge, fainter buttons), and how a Horror run ended |
| `x.py` | Horror: a lantern beam, the dead take hold of you, drained colour, silence before each round, less on the screen |
| `y.py` | Horror: crawlers are rare, and bodies reused in a later run bleed as they should |
| `z.py` | No round can get stuck on a zombie inside a wall; lost arms, lantern flickers and scares are less frequent; dark stained glass in Horror |
| `za.py` | Horror: the dead look like corpses instead of glazed china, and when the lantern fails they come closer |
| `zb.py` | Horror: the wraith is a black shroud with a long pale face; potions glow dimly in their own colours |
| `zc.py` | Horror: the dead press against the boards and reach in through the windows; the gargoyle is black stone |
| `zd.py` | Horror: an opening scene, and hounds that circle at the edge of the light before they come |
| `ze.py` | Horror: its own voices, rough as real screams are: screams, a throat rattle, weeping, nails on stone, and the blow that lands with a scare |
| `zf.py` | The gargoyle: hovers low in front of you, growls before it pounces, and crashes at your feet if you step aside |
| `zg.py` | Fair deaths in Horror (half a second between blows, none takes over 62), curses only thrown from where you can see, and nothing can jam a round |
| `zh.py` | Sparks and bolts no longer white out what you are aiming at; in Horror the last one or two come running; a gargoyle that misses skids into view |
| `zi.py` | The Arena: the pit, Abaddon and his tentacles, three sets of spells, best times |
| `zj.py` | The Arena, second pass: how he kills you, a face that comes down to yours, his own voice, a cage of tentacles, eyes in the dark, a view nothing sits in front of |
| `zk.py` | Winterhold's ice, snow, pines and far mountains, stone that no longer smears, embers in the forge, and the iPhone: notch and home bar, a Home Screen version, offline play, controller rumble |
| `zl.py` | five new Horror scares (torches dying toward you, footsteps after yours, a music box, a hammered door, words in blood) and door seals that burn bright when you can afford them |
| `zm.py` | the First Abbot's fight again (prayer you can break, halo that shatters, hands out of the floor, rings of fire), helpers that really come when a boss calls, and a fairer Winter King |
| `zn.py` | the title and end screens: a candle for a dot on the i, the dead walking behind it (in Horror one waits, and comes closer each time the light gutters), lettering built in (`w/fonts`, SIL Open Font License), what killed you and what your souls can buy, five pickups that look like five things |
| `zo.py` | every spell made of its own matter: licking flame, ice splinters, forked lightning, souls that look back at you, curses, clods of dirt |
| `zp.py` | eyes: far off two points of light, close up bloodshot and following you; a hit lights the flesh where it lands, in the colour of the spell, and the rest of the body stays visible |
| `zq.py` | nothing twice: scares, writing on the walls and sounds in the dark are dealt like cards and remembered between runs. Omens on rounds 3, 9, 12 and every third after: the Procession, Shallow Graves, Dead Silence |
| `zr.py` | the Abbey furnished, with nothing in the way: stone saints (in Horror they turn their heads, never while you can see them), gibbets, banners, books and bones on the floor, fresh graves in the yard |
| `zs.py` | Winterhold's stone king: in Horror he turns to follow you, only while your back is turned, and when the Winter King wakes the plinth is empty |
| `zt.py` | Grasping Dead raises real dead arms instead of plank ones |
| `zu.py` | Void Rift becomes a black hole; Avalanche is packed snow with stones and roots in it, and the arms of whoever it rolls over |
| `zv.py` | Winterhold's ice is clear, with the dead under it; in Horror one follows beneath your feet and knocks. Fixes blank strips in the wooden floors |
| `zw.py` | Weight in the hands: a real closing fist, a gesture for each way of casting, draughts you drink, a lag when you turn. A bought door strains and bursts apart |
| `zx.py` | A hidden quest in each map that starts when all five skulls are awake, with its own ending: hold the chapel through the last mass, or walk an unseen king through a blizzard to his grave. `rite.js` plays both through |
| `zy.py` | Each kind of magic lands with its own sound, kills are heard and marked, misses chip the walls, explosions hush the wind and music, and bodies keep sparking or smouldering |
| `zz.py` | The Cinderworks, a third map: a dead bell foundry. Light the great furnace, pour molten iron across the floor, drop the hammer. Its own layout, look, draught, quest and ending |
| `zza.py` | The Cinderworks, second pass: iron, wood and sand underfoot each sound right, the first river runs round the bell and pays better, and in Horror someone stands in the furnace and something knocks inside the bell |
| `zzb.py` | When your magic falls behind, the nearest better book, forge or altar you can reach and afford glows and says so once |
| `zzc.py` | No two of the dead come at you the same way: bent backs, hanging heads, five ways of reaching. The head you hit is the head you see. In Horror the jaw drops and the head shudders before a blow. Cold night light in the Cinderworks |
| `zzd.py` | The storm, in Horror: lightning shows the whole room for a blink, thunder follows, and now and then the first pulse shows a crowd of the dead that the second shows much closer. They are only a sight. Two pulses at most, one soft glow with reduced motion |
| `zze.py` | Up close: walls and floors keep their grit at arm's length, the Abbey's door sides are laid in blocks and the foundry's are riveted, finer timber, and real skulls in the crypt |
| `zzf.py` | Room to run: with the doors open, the ring of rooms on every map is clear from doorway to doorway, and lone objects are round to the touch instead of square |
| `zzg.py` | The staff strike is on F instead of V, and E alone is the use key |
| `zzh.py` | The dead walk on their own feet: knees, planted steps, weight and cloth that follow the legs. The Cinderworks put in order: no slag through the floor, whole bells, nothing in a doorway or in front of a spell, and wood grain that runs along the plank |
| `zzi.py` | Found by playing: fine wood grain, boarded fortress doorways, spells that no longer white out the snow, a veil you can see through, hints that wait for titles, earnings that add up |
| `zzj.py` | The dead, seen close: faces with eyelids and separate teeth, real strands of hair and fur, true skulls, new wolf, hound, gargoyle, wraith and bloated bodies, the Bellfounder's cracked bell, fangs and spines on the devil |
| `zzk.py` | The world, seen close: stone, rusted iron, bronze, coal, cloth, glass and wood each with their own surface, drifted snow, real firs, mountains and ice, carved tomb figures, cut crystals, glowing embers, your own hand and staff |
| `zzl.py` | The things in the rooms: board crates, coopered barrels, a carved throne, cut gravestones and crosses, melted candles, slept-in beds, painted window saints, a block-built mausoleum, churned earth, close-up stone grain, darker blood, glass health and mana bars |
| `zzm.py` | The dead, rebuilt: adult proportions, arms and hands with muscle and tendon, torn rags, real chain links, veins and running blood laid on the shape, sharper skin, cloth and rusted iron, rim light, burning eyes, a gargoyle with a proper scowl |
| `zzn.py` | Feet pinned to the floor itself, so stopping or turning cannot drag them. Hounds and wolves with jointed legs, a trot and a gallop, new heads, hides and cold fire. The devil rebuilt: a fanged skull, ridged horns, a hide split by molten cracks |
| `zzo.py` | The devil's own wings: an arm, a wrist and five clawed fingers with torn, veined skin between them, which fold like a fan and beat |
| `zzp.py` | The two great bosses rebuilt: the Winter King in frozen plate with a heart of ice behind his ribs, and the Bellfounder under his own bronze with a furnace in his chest |
| `zzq.py` | Faults found by playing for hours: the sleeve in a staff strike, streaks on stone close up, the staff missing on an upright phone, a fireball that filled the screen as it left the staff, words over a boss's health, labels on the map, room names in doorways |
| `zzr.py` | The cauldron, the well and the crucible roll evenly over every spell in the game, including the ones sold on other maps |
| `zzs.py` | Found by a full audit: damaged saves are mended instead of crashing, a clear message when the download is blocked, a pause when the device takes the picture away, sliders a thumb can catch |
| `zzt.py` | Better value from Chain Lightning, field of view, inverted look and changeable keys, carved stones and large scenery drawn only where they can be seen, a preview picture for shared links |
| `zzu.py` | Every round brings more enemies than the last, with no limit, and hounds as tough as the dead around them |
| `zzv.py` | After round 9 health grows 3% a round instead of 10%: later rounds are harder because there are more enemies |
| `zzw.py` | Third person: a wizard you can see, a camera over the shoulder that stays out of walls, aim that lands on the crosshair, and a Camera switch on the pause screen |
| `zzx.py` | Third person, better: a robe that trails and swings, a real run, hips that turn into a sidestep, a camera that follows softly and sits higher and further back, blood and forged staves shown on the wizard, a cold blue blink |
| `zzy.py` | The skulk: a starved, collared thing with wet hair and a mouth split to the ears that crawls the walls on claws that stay planted, clicks faintly, keeps behind you, runs when you look at it, and jumps |
| `zzz.py` | The wizard's run in third person: long strides with both feet off the floor between them, knees and heels up, arms and staff driving, a lean, and the robe caught up over the leading knee and streaming behind; footsteps heard as each foot lands |
| `zzza.py` | Third person stands him further aside so what is ahead can be seen, and his staff strike has his shoulders, hips and robe behind it; Horror's big rooms show their far walls faintly; the Cinderworks' walls get bricked-up arches, pipes with gauges and valves, tool racks, riveted patches, rungs, foremen's boards, and rust and salt running down the brick |
| `zzzb.py` | Speed: the picture jumps to the sharpness a machine can hold at a steady rate, tries for sharper, and remembers it; computers use the shorter shadow and reflection sums phones had |
| `zzzc.py` | Rounds: a set number a round, released one at a time so the last appears a little later each round; runners from round 2 and sprinters from round 6; the last one left in rounds 4 to 9 runs for you; ten seconds between rounds |
| `zzzd.py` | Lighter crowds: the dead cast shadows from simpler bodies, and only the nearest four are drawn in full detail |
| `zzze.py` | When a computer is straining, zombies behind the front ones are drawn more simply before the picture loses sharpness; cheaper contact shading; lit eyes show at every distance |
| `zzzf.py` | Zombies are split into solid parts, painted from outside only and never cut, and cloth, rags and hair, which keep both sides and their holes; the graphics card can then skip what is hidden |

To add something, write a `zzzg.py` and add `zzzg` to the default list in `w/build.sh`. Building needs Python 3 and Node.

## Test

Tests need Node and Playwright with Chromium (`npm install playwright && npx playwright install chromium`). Run them from the top folder. Most print their results as JSON for you to read, rather than a pass or fail.

    node m2.js check      # everything on both maps can be reached; the Winter King fight
    node feat.js          # enemies, bosses and challenges
    node save.js resume   # also: death, corrupt, new
    node bot.js yard      # long run: nothing stuck, in a wall or NaN
    node w/climb.js       # enemies chase between heights (climb0.js for the Abbey)
    node w/new3.js        # bell rope, soul flames, sarcophagi
    node fair.js check    # blows never stack, curses come from the front, a jammed enemy is sent back in
    node garg.js check    # the gargoyle stays low, in front, and can be dodged (film <prefix> for pictures)
    node web.js           # the GitHub Pages copy on an iPhone: notch, Home Screen, saves carried across (web.js offline: no network)
    node arena.js check 1 # the Arena from start to finish (0 for Survival); arena.js bot 1 hunter 20 plays whole fights and reports how they went
    node w/hunt.js        # gargoyles and wraiths
    node tips.js land     # also: port, small; photographs tips and lists anything they cover
    node relics.js check  # every relic, the choice, and saving; shots takes pictures
    node spells.js 0      # compares every spell at a tier (0 to 3)
    node deaths.js check  # every way to die; film takes pictures
    node crowd.js         # cost of a full fight
    node gifts.js check   # every altar power, before and after the upgrade
    node strike.js check  # the staff strike and turning blows aside
    node zoo.js           # close portraits of the enemies
    node headshot.js      # the head you see is the head you hit
    node sound.js bank    # every sound: silent, broken or clipped takes
    node scream.js scares # how far Horror's scares stand above the quiet, on a phone speaker too (or: voices, dead)
    node sound.js mix     # a busy fight, listening for clipping
    node works.js check   # the Cinderworks' furnace, channels, hammer and saves (plan prints the floor)
    node nudge.js         # does a player with fading magic get pointed at something they can reach?
    node heads.js         # is the head you see the head you hit?
    node storm.js 0       # how often lightning comes, how many pulses, and that nothing is left behind
    node gait.js          # watches the feet of everything that walks: they must stay where they are put down
    node paws.js          # the same for the hounds and the wolves
    node ghost.js         # looks on every open cell for solid shapes you could walk through
    node place.js         # machines and spells must not sit in a doorway, on a window or behind a prop
    node seen.js          # hints never over titles, earnings never on top of each other or the spell list
    node port.js out 0 1 zed,hound   # portraits of any enemy (map, horror, types; `devil` for the arena)
    node look.js out 0 0 rooms       # every room from two corners, or `things` for every machine and door up close
    node cast.js out 0 5             # every spell in flight, or `drops` for the pickups
    node loop.js          # sprints the ring of rooms on each map, both ways and off to each side, and says where it catches
    node stutter.js 0     # does the first of each enemy stall the picture? (1 for Winterhold)
    node frame.js new 0   # cost of a phone-sized frame; GAME=other.html to compare builds
    node ease.js          # does the picture ease back only when it helps?
    node omens.js        # the three omens on both maps and in both moods
    node dealt.js        # scares never come round again too soon
    node saints.js       # the saints move only when nobody is looking
    node front.js        # the title and end screens on six screen sizes
    node abbot.js 0       # the First Abbot's rules (1: in Horror)
    node horror.js check  # Horror's rules; or: film <prefix> <world>, title <prefix>
    node play.js 0 pic    # pictures from a real Horror run, as the test player sees it
    node terror.js check   # crawlers, bodies that rise, the worst scares (film <world> <prefix> for pictures)
    node view.js           # nothing written on a phone sits where the zombies come from
    node grab.js check     # the beam, being grabbed, turning round (film <world> <prefix> for pictures)
    node crawl.js 0 0      # how many of the dead lose their legs, round by round
    node often.js 0 8      # how often everything happens in whole runs, and that no round gets stuck
    node walled.js         # zombies in walls get out, bodies in windows stay down
    node lamp.js check     # the lantern fails and they move (film <world> <prefix> for pictures)
    node press.js          # arms through every window
    node intro.js check    # the opening and the hounds (film <world> <prefix> for pictures)
    node die.js            # the end of a Horror run, for every kind of killer
    node gore.js check    # Horror's blood and limbs; or: film <world> <prefix>
    node glare.js 0       # Horror: is any spot bleached by your own light, or too dark to read
    node third.js 0 0     # third person: aim, camera, feet and the switch (map, horror)
    node skulk.js 0 0 run # the skulk: walls, feet, hiding and jumping (map, horror, still or run or look)
    HOR=1 node human.js x # how far the test player gets in Horror
                          # with STAY=1 it never leaves the first room, with ROAM=1 it moves when the dark settles
    node walls.js 0       # does anything end up inside a wall?
    SEED=5 node ...       # the same random numbers every load, for like-for-like pictures
    bash w/dupes.sh       # finds two functions sharing a name
    node human.js x 0 0   # difficulty: rounds a simple bot survives (last number is the map)

Set `GAME=other.html` to test a different build.

## License

Free to play and share. The code can be read but not reused without permission: see [LICENSE](LICENSE). `preview.jpg` is the picture shown when the link is shared.
