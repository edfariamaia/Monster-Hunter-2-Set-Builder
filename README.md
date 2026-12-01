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

**Wiki (Monster Hunter Freedom Unite for now):** a "Set Builder | Wiki" switch at the top of the game page opens the wiki. Its Monsters section lists every monster with its icon and what it is weakest to; opening one shows its picture, HP, size and crown sizes, weaknesses, hitzones, breakable parts, status tolerances, materials by rank and every quest it appears in (with its real HP there). Items in the wiki open the same item page as the builder. The other sections are Items (every item with its icon, rarity and where to get it), Combinations (the in-game Combination List with a success-rate calculator for Books of Combos, the Combine skill, Bomber and Trap Master), Food (the Felyne Kitchen: meals by number of chefs, the best meal for each effect, Felyne skills and the chance a chef gives one) and Skills (every skill tree, what it does and what each of its skills does).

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
| `src/convert_mhfu_wiki.py`, `src/mhfu_monster_images.json`, `src/mhfu_skill_text.json` | Add what the wiki needs (monsters, item icons, combinations, Felyne Kitchen, skill descriptions) to `src/data/mhfu.json`, with the Fandom picture chosen for each monster and the skill texts written for the site. Run it after `convert_mhfu.py`: `python3 src/convert_mhfu_wiki.py <mhfu-blacksmith repo> src/data/mhfu.json src/mhfu_monster_images.json` |
| `src/convert_mh3u.py`, `src/mh3u_images.py`, `src/mh3u_fandom_images.json` | Turn the MH3U Database into `src/data/mh3u.json` and attach Fandom renders |

Rebuild after any change: `python3 src/build.py src .`

To add another game: produce `src/data/<id>.json` in the same shape as the existing data files, add `src/games/<id>.json` (copy one of the others and edit it), add the id to `src/games/order.json`, and rebuild.

Game settings the set stats read (all optional):

| Setting | What it does |
| --- | --- |
| `torso` | Name of the Torso Up skill tree in that game (e.g. `Torso Up`, `Torso Inc`) |
| `torsoDecos` | `true` when Torso Up also copies the decorations socketed in the torso |
| `attackRaw` | True raw each Attack skill level adds or removes, keyed by activation points, e.g. `{"10": 10, "-10": -10}`. Without it, a `(+N)` in the skill description is used |
| `sharpTree` | Skill tree that gives Sharpness +1. Without it, the tree whose skill is named "Sharpness +1" is used |
| `icons` | The game's own icons for elements, statuses and crowns, as `data:` images keyed by name (`Fire`, `Poison`, `KO`, `Gold crown`…). Each game brings its own set, because icons and names change between games |

## Credits

**Monster Hunter 2:** all equipment, item, skill and location data comes from the [Monster Hunter 2 Wiki at Monster Hunter Oldschool](https://wiki.mholdschool.com/mh2/), which sources it from [mmPotato's MH2 wiki](http://mh2kaiseki.web.fc2.com/index.html) and from data mined from the game by 2Tie, Yuzucchi and Vic. English names follow the [English language patch by Break Arts](https://break-arts.com/projects/mh2dos/) and the [MHF2 wiki](https://monsterhunter.fandom.com/wiki/Monster_Hunter_Freedom_2). Thanks to the Monster Hunter Oldschool community.

**Monster Hunter Freedom Unite:** equipment, item, skill, quest, monster and location data comes from [MHFU Blacksmith](https://mhfu.vallode.com) by vallode and contributors ([source, MIT licence](https://github.com/vallode/mhfu-blacksmith)), which reads it from the game disc, with item IDs from [Daigo829/mhfu-save-viewer](https://github.com/Daigo829/mhfu-save-viewer) and [IncognitoMan/mhp2g-patterns](https://github.com/IncognitoMan/mhp2g-patterns) and the skill table from [Kolyn090/mhfu-db](https://github.com/Kolyn090/mhfu-db) (all MIT). Names and lists were checked against the [Monster Hunter Wiki](https://monsterhunterwiki.org/wiki/MHFU/Armor). The wiki's skill and Felyne skill descriptions were written for this site from the Fandom pages [MHFU: Skill List](https://monsterhunter.fandom.com/wiki/MHFU:_Skill_List) and [MHFU: Felyne Whim Skills](https://monsterhunter.fandom.com/wiki/MHFU:_Felyne_Whim_Skills) (CC BY-SA); the Felyne Kitchen tables and in-game skill texts come from MHFU Blacksmith.

**Monster Hunter 3 Ultimate:** equipment, item, skill, quest, monster and location data comes from the [MH3U Database](https://github.com/dbooga/MonsterHunter3UDatabase) app by DavianCorp (MIT licence). Links open the matching page on [Kiranico](https://kiranico.com/en/mh3u), and entries were checked against Kiranico and the [Monster Hunter Wiki](https://monsterhunterwiki.org/wiki/MH3U/Items).

The MHFU element, status, crown and monster icons are the game's own, as extracted by MHFU Blacksmith. Armor set and weapon renders, and the wiki's monster pictures (from another game when Fandom has no MHFU one; the monster page names the game), are loaded from the [Monster Hunter Wiki on Fandom](https://monsterhunter.fandom.com/) and MH2 weapon images from the Monster Hunter 2 Wiki; they are not stored in this repository.

Monster Hunter is a trademark of Capcom. This project is not affiliated with or endorsed by Capcom.
