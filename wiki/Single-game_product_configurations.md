The [game menu](Game_menu.md) of the [My Arcade Gamer V Portable](My_Arcade_Gamer_V_Portable.md) contains settings for six products. Product
0 is the 220-in-1 menu that the system uses. Products 1-5 are **single-game configurations**,
each with a menu screen and a game list of one game:

| Product | Game | Game data |
|---|---|---|
| 1 | [Cut Fruit](games/Cut_Fruit.md) | present (record 118, also on the 220-game menu) |
| 2 | [Jan Ken Punch](games/Jan_Ken_Punch.md) | present (record 116, also on the 220-game menu) |
| 3 | [Sketchpad](games/Sketchpad.md) | erased |
| 4 | [Pick Apples](games/Pick_Apples.md) | erased |
| 5 | [Frog Home](games/Frog_Home.md) | erased |

## How it works
The product index is at `$0111`. The routine at `$D9C7` copies it to `$03D5` and loads that product's
128-byte font map (which tiles draw each letter) from menu bank `$3A`. The screen shown is product index + 4, and the game
list comes from the table at ROM `$70202`.

Each product also has a line of text that the menu draws in its bottom corner (column 22, row 22).
For the 220-in-1 menu it is a single space; the single-game products have NCC308315 (products 1
and 2), NCC309315 (products 3 and 5) and NCC505315 (product 4).

## Game counts
<table align="right"><tr><td align="center"><img src="images/Menu_888888.png" width="256" alt="The 220-in-1 menu with its count patched to 888,888. Pressing Left on page 1 goes to the last page, where every entry is a random game."><br><sub>The 220-in-1 menu with its count patched to 888,888. Pressing Left on page 1 goes to the last page, where every entry is a random game.</sub></td></tr></table>

Each product's settings say how many entries the menu should claim and how many are real games:

| Product | Entries claimed | Real games |
|---|---|---|
| 0 (220-in-1) | 220 | 220 |
| 1-4 | 888,888 | 1 |
| 5 | 999,999 | 1 |

The menu numbers every entry, and fills each entry past the real limit with a random game from
the list. So a single-game product would have presented itself as an "888888 in 1" or
"999999 in 1" menu that repeats its one game, a trick used by many famiclone multicarts.

Patching the 220-in-1 count to 888,888 in an emulator shows how this works: page 1 is unchanged,
and the last page lists entries 888881 to 888888 as random games.

With only one game in the list, the routine that picks a random game not already on the page
can never find one once the first row is filled, so it loops forever. This is probably why
forcing products 1-5 leaves the menu screen empty.

## Why they are unused
The product index is cleared at start-up and never changed, so the 220-in-1 menu is always used.
Setting it to 1-5 in an emulator gives an empty blue menu screen.

An unused menu state ([sub-state 2](Unused_content.md#unused-menu-states)) draws a three-column grid
that sets the product index: a product picker, perhaps for testing. Three of the five products
would launch games whose data is not on the flash, which suggests the same menu code was shared
with other products that had these games.

---
*Categories: Firmware, Unused content*
