# Dynasties Ledger Editor

An unofficial, offline save editor and compendium for **Dungeons & Dynasties**.

> Fan-made tool, not affiliated with or endorsed by the game's developer or publisher.
> Always back up your save before editing.

**Open it:** https://miksonus.github.io/dynasties-ledger-editor/

Or download [`index.html`](index.html) (Download raw file) and open it in any modern browser (Chrome, Edge, Firefox). Nothing to install, and it works without an internet connection.

Shared with the developer's permission.

**简体中文 / 繁體中文:** 编辑器提供简体中文和繁體中文界面（右上角切换），职业、特质、物品等名称采用游戏自带的中文译名。使用前请先备份存档：游戏内「设置 → 备份存档」。

**Experimental version:** https://miksonus.github.io/dynasties-ledger-editor/experimental.html (see [Experimental version](#experimental-version) below).

![Hero sheet](screenshots/1-hero-sheet.jpg)

## What it does

- **Heroes** (roster and tavern recruits): name, age, level, CA and PA, all 30 attributes and 7 hidden attributes, morale, condition, stress, fatigue, contract years and wage, injuries, and the grave wounds healed. The sheet says whether the delver counts as worn out the way the game decides it since patch 0.312: never while a self-blade vow is still open or when grave wounds are set not to end careers, and a delver who is not yet a Veteran can be kept on until the next grave wound.
- **Natural best and natural gifts**: every attribute box shows the natural best, how far training can raise it, worked out from PA (on the game's curve since patch 0.312), class and kindred the way the game does it. Since patch 0.313 only tanks raise Threat, so for every other role the Threat box shows no limit. With the Class Pass on, the natural bests come from the game's Class Pass tables (damage dealers are weighed differently there; the new callings use the weights of the game's fix of 29 December 2026), and a non-tank whose path move draws foes onto them may raise Threat again, as in the game. A value set above the natural best is marked as a natural gift, which the game keeps.
- **Traits**: add or remove traits from a searchable list with every trait's description, filtered by tone, category or rarity. Clashing traits (for example Brave and Cowardly) are handled the way the game handles them. Copy one hero's traits to any others you tick, added to theirs or in place of them.
- **Foes** (patch 0.401): the kind of foe a delver favours (+4 morale going into its delves) and the kind they dread (+6 stress), their record against each kind, and what growing up among them does. Both can be changed; as in the game, never the same kind for both. The three vows about the foes (Drive Them Out, Face the Fear, Back for the Chief) can be sworn too, with the kind of foe, the region or the chief they are about.
- **Lasting marks**: see, give or take away the mark a grave wound left, or have it taught around or tended by the Stillroom at once, with the potential and attributes the game takes and gives back.
- **Delver codes**: read a DD1 or DD2 code (in the game: Settings, Docket) into a delver, or make a DD2 code of any delver for the game.
- **Contract clauses** (patch 0.401): the release clause, result bonus and promise of play a delver's oath carries.
- **Trust**: the hero sheet shows how the delver stands with the guild in the game's own words, what it is built from (kept and broken promises, rewards, leave, a friend sold, terms refused and the rest), and a grievance if they hold one. Forgive clears what they hold against the guild and keeps the good.
- **Conviction, flaw and vow**: pick any of the game's 55 convictions, 54 flaws and 80 vows. Each one comes with its description, the line the delver speaks for their conviction, how a vow is kept, and its reward. You can also mark a vow as kept, with the game's reward. A vow taken up from a fallen or retired delver shows whose it was.
- **Moves**: class (and with it the signature move and second calling), and the Grizzled choice: deeper move, second calling or gift. In a guild with the **Class Pass** (patch 0.4) the class list adds the nine new callings, and the sheet shows the delver's path the way the game reads it: the name they are known by (with Master after mastery), their path or kept calling at veterancy 5, the veterancy 10 choice (sharpened, a marked path, a deed mark, or a gift), veterancy 15, how far they are toward the deed marks of their role (patch 0.401), the role a path leans to, the path they prefer, and every path of their calling with its move and the marked path they qualify for.
- **Bonds and notes**: the bond between any two delvers on the roster (-100 to 100), partners, marriage, kin and mentor, with the game's own rules (kin cannot be partners, one partner each, only partners marry), and the note the game shows on the delver's sheet.
- **Items**: edit everything about an item, or forge one from the game's own templates with the game's formulas. Since patch 0.4 the catalog also holds the Class Pass weapons of each new calling, the named legendary of every calling, the Warding Focus and the Mending Blade (shown in Class Pass guilds), and The Drowned Bronze from the legendary quest. A piece that turns a condition away can be forged with its full bonus (the game's own stronger recipe for waders, cloaks, hides and wards). Quality goes from 0.55 (the worst piece picked up after a war) to 1.425 (the best one the Forge can make). There is a searchable catalog of the item families the game draws from, and you can move items between heroes and the stash. Make several identical pieces at once. Cursed items are marked, and the editor can take them off. A beast's piece can be refitted as part of them, the way the Nails & Blade does it (with the name of that part, all stats kept, locked), and the refit undone.
- **Outfit the roster** in one click: every hero you tick gets the gear the game itself would rate best for them (by role, gear priorities, the class's weapon type and the class an item favours; crit, block and damage reduction count only up to the fight limits, as in the game), at the rarity, tier and quality you choose, with names drawn from the game's own. Cursed items and items with negative traits are left out. In the same window you can change the gear priorities for each role and for each hero (the ordered list of stats the game's Armoury keeps, with the line below which nothing is wanted), and write them into the save so the game keeps choosing gear the same way.
- **Quartermaster's shop**: edit, forge or remove what is on this season's rack, or take an item to the stash for free.
- **Guild**: name, gold, renown, plus quick actions for the whole roster. Since patch 0.401 also the two switches the game keeps in the save (Foes on the move, and whether rival guilds may ask to borrow your delvers), and what the realm is saying about your guild, with a way to end the talk.
- **Missing delvers**: delvers lost on the road can be brought home, either the way the game's search party brings them (worn, lightly hurt, a little older and a little weaker the longer they were gone) or simply as they left. A free bed is needed, as in the game.
- **Friend groups**: the circles the game works out from partners, strong bonds and family, and which circles are at odds.
- **Realm Deck**: in ledgers founded with the term A Realm of Its Own, each region's two cards, set the way the game's founding screen does (never two of the same kind).
- **Guild Hall**: the hall's level, the first beds (the beds the guild was founded with plus any added later, up to 18), every wing's level and specialisation, the capstone, and work in progress (move the completion day, finish it now, or stop it with the game's refund). Beds count the first beds, the inn and the Grand Circle the way the game does.
- **Staff**: everyone on the guild's council: name, skill (grade and wage follow it the way they do after study in the game), wage and contract years. Bring someone back from study or leave at once, or have a newly signed one arrive now.
- **Academy**: the Academy's name (0-100), the seasonal investment, and the region and the role or calling the Academy looks for (with the yearly fee the game charges for the role or calling). Since patch 0.4 the Academy looks in a region, not a kindred; the list holds only the regions the game lets your guild choose.
- **Town**: the town your guild sits in, with its kind (patch 0.314: Bounty town, Coaching town and the other 34) and whether it gives you its bonus: the town meter, building ranks, repairs, growing the town up to a Great City (12 plots, two buildings to a plot), adding or removing a building (the list holds only what the game allows for that region and town size, including the Library, the Bank, the Nails & Blade and each region's eating house, and never the building already in scaffold), the materials kept from the last work, and finishing or stopping the project in progress the way the game does, take-downs included (stopping gives back the gold the guild paid in and keeps the materials).
- **Districts, streets and the Library**: raise any two standing buildings into a district (Great City only; as in the game, the second building moves onto the first one's plot; the six named districts, such as The Exchange, work 30% stronger instead of 20%), raise any street up to community rank 10, the streets added for other guilds settling in the town included, and choose which books stand on the Library's shelf.
- **Quick max buttons** that stay within the values the game accepts (attributes 20, CA and PA 200, hall 6, wings 3, staff skill 100, and so on).
- **Full list of changes** on the Save page: every value you changed, old and new, grouped by area, before you download anything.
- **Compendium**: attributes, classes, kindreds, Dungeonborn beasts (all ten kinds, where they come from and the rules for them), all traits, convictions, flaws and vows, synergies, items and modifiers, growth and career rules, hall wings with their specialisations and capstones, town buildings and regional signature buildings, the Nails & Blade, staff, the Academy, the Library, districts (the named ones too) and streets, and a table of every limit. Since patch 0.313 also a natural best calculator (any class, kindred and potential), the new rules for Train and Hone, Threat, the Training Yard's limit, grave wounds, oaths and numbered names, and a Realm tab with the seven Wonders, trade and town economies, every Realm Deck card, the lords of the roads, mayors, and legends' pensions and portraits. The natural best calculator covers all 18 callings. Since patch 0.4 a Paths page (the nine new callings, all 36 paths with their moves and leanings, all 54 marked paths and who qualifies, the gifts), and on the Realm tab the four legendary quests, the 36 kinds of town, contacts, honours, veterancy 15, praise, the war traits and the other changes of patches 0.314 and 0.4. Since patch 0.401 a Foes page (the nine kinds of foe, which regions they hold, their giants and beasts, pressure, chiefs, strongholds and the four great cards), the nine deed marks, the Class Pass synergies and the new legendary manifest rolls, the 24 curios with their fixed bonuses, and where each range of item quality comes from.
- **Windows** (trait picker, item editor and the rest) can be resized from any edge or corner and moved by the title bar; each keeps its size.
- **Nothing is dropped without a question**: opening another file, reloading or leaving the page, or closing the item window asks first when there are changes not saved yet. A number field left empty goes back to the value it had.
- **Hover help** on almost every value.
- **Languages**: English, Polish, **Simplified Chinese** and **Traditional Chinese** (switch at the top right). The Chinese names of callings, paths, traits, vows, items, wings, buildings and regions are the game's own.

![Trait picker](screenshots/3-trait-picker.jpg)

![Convictions and vows](screenshots/2-convictions-vows.jpg)

![A lasting mark and a vow about the foes](screenshots/19-lasting-mark-vow.jpg)

![Guild Hall](screenshots/6-guild-hall.jpg)

![Town](screenshots/7-town.jpg)

![Districts, streets and the Library](screenshots/9-districts-library.jpg)

![Staff and Academy](screenshots/10-staff-academy.jpg)

![Natural best and a natural gift](screenshots/11-natural-best.jpg)

![Missing delvers, friend groups and the Realm Deck](screenshots/12-missing-friends-realm.jpg)

![Class Pass: moves and path on the hero sheet](screenshots/14-class-pass-path.jpg)

![Bonds and notes](screenshots/8-bonds-notes.jpg)

![Simplified Chinese](screenshots/16-chinese.jpg)

## How to use it

1. In the game: **Settings, Back up save** (or copy the save file somewhere safe).
2. Click **Open save** and pick `slot1.sav` (or the slot you play) from
   `%APPDATA%\io.itch.brettlittle.dungeons-and-dynasties\saves`
   (paste that path into the address bar of the file dialog).
3. Make your changes.
4. Go to **Save**, read the list of changes, and choose one of these:
   - **Recommended:** download the backup `.json`, then in the game use **Settings, Restore...** and pick that file. The title screen option **Load a Ledger, From a backup file** works too.
   - **Or:** download the `.sav`, close the game, and put the file in the save folder in place of the old one. If you opened a `.json` backup, first pick which slot the `.sav` replaces. In Chrome and Edge a save dialog opens, so you can save straight into the save folder.

The editor recomputes the save's signature, so the game does not mark the save as changed outside the game.

## Good to know

- Everything happens in your browser. Your save is never uploaded anywhere.
- Demo saves are refused: the editor works with the full game only.
- Built from the game as of 29 December 2026 (patch 0.401, Steam build 27768592, save versions 26 and 27, the Long Year option and the Class Pass included). The Class Pass is still experimental in the game itself, so its numbers may change from patch to patch. A game update may change things: if the editor warns about an unknown save version, get the latest copy from the link above before editing.
- The game writes an item's name into the save as plain text, in the language it was made in, and never translates it later. The editor does the same: items made or reforged with the editor in Chinese get the game's Chinese names, and with English or Polish its English ones. If you want English names, switch the editor to EN before you make the item.
- On load the game moves a weapon that does not suit the hero's class to the stash, and puts a beast's kind trait back. The editor warns about both.
- The game does not turn the day while the roster has more delvers than the hall has beds, so the editor refuses a hall change that would cause that. A delver out on loan to another guild does not take a bed.
- Finishing a town project in the editor keeps the Wonder's work on the Quest Board, as the game does.
- The game redraws the Quartermaster's rack at the start of every season (every 30 days), so shop edits last until then.
- A natural gift stays, but training never raises that attribute further. Beasts have no gifts.
- In the game a district or a community is a project that costs gold and labour, and a community needs every home in every street taken first. The editor adds them at once.
- A ledger whose Guildmaster has given up the chair and waits on the road for a new one opens too; the editor says so at the top of the Guild page.
- Partners with a bond of -60 or lower split after their next delve together, unless they are married: a married couple never parts.
- In the game first beds can only be added, never taken away, and a refitted piece cannot be taken off the beast. The editor can lower first beds back to the founding number, and Undo the refit gives the piece back as it was, as the game does once the beast is gone.
- In a save the 0.313 rule for Threat has not reached yet, the game moves Threat raised on a delver who is not a tank into other attributes the first time it opens the file. The Save page says so when it applies.
- Changing a class to one with another role can earn the game's achievements for switching roles; the Save page names the delvers. Editing a save can affect achievements and the game's balance. Use at your own risk.

![Item forge and catalog](screenshots/4-item-forge.jpg)

![Compendium](screenshots/5-compendium.jpg)

![Compendium: the kinds of foe](screenshots/18-compendium-foes.jpg)

## Experimental version

**Open it:** https://miksonus.github.io/dynasties-ledger-editor/experimental.html (or download [`experimental.html`](experimental.html)).

Everything above, plus a **Realm** page for parts of the world that patches 0.312 to 0.401 added and that the game is still settling, and path choices on the hero sheet. These edits follow the game's code, but the game may work them out again later or treat them differently than you expect, so treat them as a test and back up your save first:

- **Town economies**: set any town to Struggling, Getting by, Doing well or Thriving (with the town's hidden standing to match, so the word holds for a season at least; after that the game carries on from there).
- **The region's Wonder**: give gold to your home region's Wonder from the treasury, the way the game takes it (1 renown for every 1,000 gold, the stage starts to settle once its 60,000 is in).
- **Loans**: change the day a delver on loan, in either direction, goes home.
- **Lords of the roads**: make peace with a lord who bears a grudge, or make one a close friend.
- **Mayors** (read only), and **legends' pensions and portraits** from the Hall of Legends.
- **The Class Pass** (patch 0.4): bring it in the way the game's Settings button does (for good; delvers already past veterancy 5 may then choose a path, free). On the hero sheet choose the path at veterancy 5 (or keep the calling), the veterancy 10 choice (sharpen, the marked path or deed mark they qualify for, or a gift) and mastery at veterancy 15. Changing a path already chosen works like a finished retrain: a veterancy 10 choice made on the old path is taken back and the game offers it again. The game gives or takes 3 morale for the delver's preference; the editor changes no morale.
- **Legendary quests** (patch 0.314): where each of the four stands (won, taken by a rival hall, on the board, on the road, still to come), which one the game will post next, letting one taken by a rival come back, and counting one as never posted.
- **Kinds of town**: every town's kind and whether it gives you its bonus, and the kind of a hold you founded yourself (any kind that fits its region).
- **Contacts**: Tavern regulars from the town, their good and failed jobs and their nature; make one a contact, bring back one who took their work elsewhere, or end a contact.
- **Honours**: a delver's freedom of a town, standing in a region and place in a patron's retinue: give one, take it away, or make them welcome again.
- **Foes in the regions** (patch 0.401): how hard each kind of foe presses in each region, driving back foes who came from elsewhere, chiefs (dismissing one closes the stronghold), bounties, lairs closed after a lost fight and a ward lent to a rival hall.
- **Writing contract clauses** (patch 0.401): turn Contract Clauses on in a ledger founded without it, and write a release clause, a result bonus or a promise of play into an oath, with the game's prices and wages, or strike one out.
- **The great cards**: which great card of the Realm Deck comes next and when, and changing it.
- **The Stillroom's shelf**: how many of each region's stores and potent finds are on it, up to what the shelf holds.
- **Achievements** are kept by the game outside the save file (on your computer and on Steam), so the editor cannot see or change them. The game can still give one for what it finds in an edited save, such as a changed role.

![Experimental: the Realm page](screenshots/13-experimental-realm.jpg)

![Experimental: legendary quests and kinds of town](screenshots/15-experimental-legendary-towns.jpg)

![Experimental: how hard the foes press](screenshots/17-experimental-foes.jpg)

![Experimental: the great cards and the Stillroom's shelf](screenshots/20-experimental-great-cards-stores.jpg)

## Credits and licences

- Game names, descriptions and data belong to the game's developer and publisher. They are shown here only to describe the game.
- Embedded fonts: Cinzel, EB Garamond and Lora, under the SIL Open Font License 1.1. The full notice is at the top of `index.html` and `experimental.html`.
