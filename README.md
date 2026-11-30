# Monster Hunter Set Builder

An unofficial fan tool for the classic Monster Hunter games. Pick a game on the home page:

- **Monster Hunter 2 (Dos)**: the Japan-only PS2 game, with armor levels, upgrade trees and seasons.
- **Monster Hunter Freedom Unite**: the PSP game, with Low, High and G Rank and Armor Spheres.
- **Monster Hunter 3 Ultimate**: the 3DS / Wii U game, with the Switch Axe, Moga Woods, the Argosy and G Rank.

In each game you can:

- Build up to 10 named sets (weapon plus 5 armor pieces) and socket decorations into their slots.
- See the set's total attack, element, defense, resistances, skill points and active skills.
- Get every material the set needs, step by step, with a "have / left" counter, and mark the gear you already own.
- Look up any weapon, armor piece, decoration or item: stats, skills, materials, and where to get each material (carves, quest rewards, gathering spots, combinations, shops, Veggie Elder trades).
- Compare gear side by side, share a set with a link, and plan item bags.

Everything runs in the browser. There is no server and no login. Each visitor's sets are saved only in their own browser, separately for each game.

Open the site: https://edfariamaia.github.io/Monster-Hunter-2-Set-Builder/

## How the site is built

The pages are generated from `src/`:

| Path | What it is |
| --- | --- |
| `src/template.html` | The builder itself, shared by every game |
| `src/home.html` | The home page with the game picker |
| `src/games/<id>.json` | Each game's settings: name, links, ranks, what features it has |
| `src/games/order.json` | Which games the home page lists, in order |
| `src/data/<id>.json` | Each game's data (items, weapons, armor, decorations, skills) |
| `src/build.py` | Writes `index.html` and `<id>/index.html` for every game |
| `src/convert_mhfu.py`, `src/mhfu_images.py` | Turn the MHFU Blacksmith data into `src/data/mhfu.json` |
| `src/convert_mh3u.py`, `src/mh3u_images.py`, `src/mh3u_fandom_images.json` | Turn the MH3U Database into `src/data/mh3u.json` and attach Fandom renders |

Rebuild after any change: `python3 src/build.py src .`

To add another game: produce `src/data/<id>.json` in the same shape as the existing data files, add `src/games/<id>.json` (copy one of the others and edit it), add the id to `src/games/order.json`, and rebuild.

## Credits

**Monster Hunter 2:** all equipment, item, skill and location data comes from the [Monster Hunter 2 Wiki at Monster Hunter Oldschool](https://wiki.mholdschool.com/mh2/), which sources it from [mmPotato's MH2 wiki](http://mh2kaiseki.web.fc2.com/index.html) and from data mined from the game by 2Tie, Yuzucchi and Vic. English names follow the [English language patch by Break Arts](https://break-arts.com/projects/mh2dos/) and the [MHF2 wiki](https://monsterhunter.fandom.com/wiki/Monster_Hunter_Freedom_2). Thanks to the Monster Hunter Oldschool community.

**Monster Hunter Freedom Unite:** equipment, item, skill, quest and location data comes from [MHFU Blacksmith](https://mhfu.vallode.com) by vallode and contributors ([source, MIT licence](https://github.com/vallode/mhfu-blacksmith)), which reads it from the game disc, with item IDs from [Daigo829/mhfu-save-viewer](https://github.com/Daigo829/mhfu-save-viewer) and [IncognitoMan/mhp2g-patterns](https://github.com/IncognitoMan/mhp2g-patterns) and the skill table from [Kolyn090/mhfu-db](https://github.com/Kolyn090/mhfu-db) (all MIT). Names and lists were checked against the [Monster Hunter Wiki](https://monsterhunterwiki.org/wiki/MHFU/Armor).

**Monster Hunter 3 Ultimate:** equipment, item, skill, quest, monster and location data comes from the [MH3U Database](https://github.com/dbooga/MonsterHunter3UDatabase) app by DavianCorp (MIT licence). Links open the matching page on [Kiranico](https://kiranico.com/en/mh3u), and entries were checked against Kiranico and the [Monster Hunter Wiki](https://monsterhunterwiki.org/wiki/MH3U/Items).

Armor set and weapon renders are loaded from the [Monster Hunter Wiki on Fandom](https://monsterhunter.fandom.com/) and MH2 weapon images from the Monster Hunter 2 Wiki; they are not stored in this repository.

Monster Hunter is a trademark of Capcom. This project is not affiliated with or endorsed by Capcom.
