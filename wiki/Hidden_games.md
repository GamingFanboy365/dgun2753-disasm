The [My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) has 28 **hidden games**: [launch records](Launch_record.md) that the
[game menu](Game_menu.md) can never start. They fall into three groups. All were booted directly from their
records in [Furbtendulator](Furbtendulator.md) (with `tools/bootgame.py`).

## Past the end of the list
The main game list has 226 entries, but the count at ROM `$7023B` is 220 (`$DC`), so the menu stops
before the last six. All six are complete, working games.

| List entry | Record | Game |
|---|---|---|
| 221 | 245 | [Shrew Mouse](games/Shrew_Mouse.md) |
| 222 | 237 | [Labyrinth](games/Labyrinth.md) |
| 223 | 239 | [Magic Bubble](games/Magic_Bubble.md) |
| 224 | 227 | [First Defender](games/First_Defender.md) |
| 225 | 223 | [Dark Castle](games/Dark_Castle.md) |
| 226 | 233 | [Goblet Tower](games/Goblet_Tower.md) |

## In no list
These 17 records have a name and complete game data, but no game list points at them. All work.

| Record | Game | Notes |
|---|---|---|
| 14 | [Hard Mission](games/Hard_Mission.md) |  |
| 22 | [Aviator](games/Aviator.md) |  |
| 30 | [Craps](games/Craps.md) |  |
| 66 | [Puzzle Blocks](games/Puzzle_Blocks.md) |  |
| 70 | [Roulette](games/Roulette.md) |  |
| 76 | [Sudoku](games/Sudoku.md) |  |
| 86 | [Bubbles](games/Bubbles.md) |  |
| 98 | [Icarian](games/Icarian.md) |  |
| 103 | [Oldmaid](games/Oldmaid.md) |  |
| 123 | [Sunken Ship](games/Sunken_Ship.md) |  |
| 125 | [The Hacker](games/The_Hacker.md) |  |
| 129 | [Mahjong](games/Mahjong.md) |  |
| 133 | [Vangvard](games/Vangvard.md) | another build of [Vanguard](games/Vanguard.md): 74% of the program is identical, but the title screen differs |
| 144 | [Blocks World](games/Blocks_World.md) |  |
| 152 | [Crazy Eightes](games/Crazy_Eightes.md) | spelled this way in the name table |
| 160 | [Falling Blocks](games/Falling_Blocks.md) |  |
| 176 | [Jumping Kid](games/Jumping_Kid_%28record_176%29.md) | a different program from the listed [Jumping Kid](games/Jumping_Kid_%28record_49%29.md) |

## Missing
These five records describe 512 KiB games at `$380000-$5FFFFF`, but that area is erased (all `$FF`)
in both dumps, so they show a black screen. Three of them belong to the unused
[single-game product configurations](Single-game_product_configurations.md).

| Record | Game | Used by |
|---|---|---|
| 0 | [Pick Apples](games/Pick_Apples.md) | product 4 |
| 1 | [Sketchpad](games/Sketchpad.md) | product 3 |
| 2 | [Got On](games/Got_On.md) | nothing |
| 3 | [Merry Christmas](games/Merry_Christmas_%28record_3%29.md) | nothing (the playable Merry Christmas is [record 55](games/Merry_Christmas_%28record_55%29.md)) |
| 4 | [Frog Home](games/Frog_Home.md) | product 5 |

## Playing them
`tools/bootgame.py ROM N OUTDIR` changes the first entry of the menu list to record N in
a copy of the ROM and starts it through the real launcher. On hardware, the same can be done by
patching the first list entry at ROM `$702D8` (four bytes: name pointer, record number, 0).

---
*Categories: Unused content, Lists*
