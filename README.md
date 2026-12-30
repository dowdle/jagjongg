<p align="center"><img src="docs/img/logo.png" width="520" alt="JagJongg"><br><img src="docs/img/turtle.png" width="360" alt="A turtle with a mahjongg board on its back"></p>

# JagJongg

Mahjongg solitaire for the **Atari Jaguar**, modeled after [KMahjongg](https://apps.kde.org/kmahjongg/) of the KDE project.

**Download:** [JagJongg 1.1](https://github.com/dowdle/jagjongg/releases/tag/v1.1), the current version,
[JagJongg 1.0](https://github.com/dowdle/jagjongg/releases/tag/v1.0), the first release, or
[all 17 earlier builds](https://github.com/dowdle/jagjongg/releases/tag/development-builds), to see how it developed from the first test on.

- 71 boards, all on one screen, with a magnifier. Every deal can be won.
- Hints, undo, mixing, a pause, and the board seen from all four corners
- High scores for each board, saved in the cartridge, and on the memory card of a GameDrive
- A game for two, against the clock
- A tutorial of seven lessons that you play
- Four tile sets, 21 backgrounds, four tunes
- Controller or Atari ST mouse

| | |
|---|---|
| ![A game](media/screens/board.png) | ![The boards](media/screens/layouts.png) |
| ![Imperial Jade tiles](media/screens/tiles-3.png) | ![Two players](media/screens/two-players.png) |

## Watch it

[![Demo video: 3 minutes 24 seconds of gameplay](docs/img/demo-video.jpg)](https://www.youtube.com/watch?v=PL1pukjFc78)

The [demo video on YouTube](https://www.youtube.com/watch?v=PL1pukjFc78) shows all features in 3 minutes and 24 seconds.

[![The making of JagJongg: test 1 next to version 1.0](docs/img/making-of-video.jpg)](https://www.youtube.com/watch?v=p6TgwgagdJc)

[How JagJongg was made](https://www.youtube.com/watch?v=p6TgwgagdJc) tells the whole story in 15 minutes and 41 seconds, including what went wrong.

## Play it

Download [`release/jagjongg-1.1.j64`](release/jagjongg-1.1.j64), a cartridge image of 4 MB, and use it with

- a real Jaguar and a flash cartridge that takes 4 MB games, such as the GameDrive,
- a MiSTer with the Jaguar core, or
- an emulator that takes 4 MB cartridges.

It was play-tested on a real Jaguar with the controller, on a MiSTer, and with automatic tests in an emulator.
High scores were confirmed to survive switching the power off and on, on both the Jaguar and the MiSTer; on the MiSTer, so were
the tile set and board layout.
A mouse adapter on a real Jaguar has not been tried yet. **Reports from other real Jaguars are very welcome**, above all with a mouse.

No mouse? The controller is very fast. A tap on the D-pad moves the pointer by a pixel or two, holding it speeds the pointer up within a
moment. `*` jumps straight to the previous free tile, `#` to the next one. Press them one at a time: both together
go back to the title screen and give up the running game without asking. Once you have learned the movement, picking exactly the right tile
is a snap: on the real Jaguar, the author cleared a board faster with the controller than before with a mouse.

For the mouse on a MiSTer, set Port 1 or Port 2 to "Mouse" in the core's menu. Open that menu once before switching off: that is when
the MiSTer writes the saved scores to its card.

### Earlier builds

Want to see how the game developed? All 17 [development builds](https://github.com/dowdle/jagjongg/releases/tag/development-builds), from
the first test to the last release candidate, can be downloaded, with a list of what was new in each and which bugs it had.

## What is new

**1.1**
- With a GameDrive (firmware 1.11 or newer), scores and settings are also kept in a file on its memory card, `JAGJONGG.SAV`. Scores already in the
  save chip are taken over.
- The default tile set is drawn anew: clearer numbers, characters and circles
- The same program as in [OverDrive](https://github.com/dowdle/overdrive) 1.0.2, a cartridge with this and two more games

## Documentation

The instructions and the manual were written for version 1.0; the game is played the same way.

- [Instructions](release/jagjongg-instructions.pdf)
- [Game manual](release/jagjongg-manual.pdf), a booklet in the style of the 1990s
- [The manual to print and fold](release/jagjongg-manual-print-and-fold.pdf): letter paper, both sides, flip on the short edge, 100 %

## Found a bug?

Please open an [issue](../../issues) and tell us what you did, what happened, and what you play on (Jaguar and cartridge, MiSTer, or which
emulator). A photo or screenshot helps a lot.

## Build it

You need Python 3 and Budfolk's Jaguar tools (<https://atari-jaguar.com/>), unpacked to `sdk/jaguar-tools`, or anywhere else with the
variable `JAGTOOLS` pointing there. Then:

    cd jagmahjongg
    sh build.sh cart        # makes build/jagjongg.j64

The source is described in [jagmahjongg/README.md](jagmahjongg/README.md). `overdrive/` has the files shared with OverDrive, for saving to a memory card. `docs/` has the scripts that make the PDFs.

## How it was made

In one evening and night in December 2026, as a conversation between a person and an AI.

- **Scott Dowdle** had the idea, decided on the features and the look, play-tested it on a MiSTer along the way, found bugs that automated
  tests missed, and said when it was done.
- **Claude**, an AI by Anthropic, did all of the coding (C and jc), the music and sound effects, the turtle and logo, the conversion of the
  tiles, the automated testing in the emulator, the manual and both videos.

## Thanks

- **KMahjongg** by the KDE Games team: game design, boards and tiles. Mathias Mueller, Mauricio Piacentini, Christian Krippendorf,
  alchark and others; tiles by Raquel Ravanini, Robert Buchholz, James L. Hammons and Eugene Trounev
- **Shanghai**, published by Activision, for the idea of the game for two
- **Budfolk** for the Jaguar compilers, linker and emulator, with Moira, libco, Dear ImGui and SDL
- Inkscape, Pillow, Python and the MiSTer project

## License

GNU General Public License, version 2 or (at your option) any later version; see [COPYING](COPYING). No warranty. This is a hobby project,
not made, licensed or endorsed by Atari, KDE or Activision. Atari and Jaguar are trademarks of their owner.
