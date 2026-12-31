# LED War

The card game War for blind and sighted players. You can play it entirely by
ear: each card is a beep, and higher cards beep higher. Sighted players see a
dark table with cards of light. Both play the same game by the same rules.

No handheld of about 1980 with War was found. So this is a new game, made in
the style of the old ones.

Play starts the classic game. For more kinds of game, set Game type in the
main menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-war/releases/latest) and run it. You
do not need Python or an administrator password. The installer is not signed,
so Windows may warn about it. If there is no release yet, run it from the
source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

Each player gets the same number of cards, face down. Nobody chooses anything:
the cards decide.

Press Enter for a battle. All players turn up their top card, and the highest
rank takes all of them. Aces are the highest.

If the highest cards are equal, there is war. Press Enter again: those players
lay one card face down and one face up, and the higher new card takes
everything. It can come to war again.

A player who has too few cards for a war lays all of them, and the last one
counts. A player with none left loses the war.

The cards you win go under your pile. Who has all cards wins. If the same
cards come back in the same order, the game would never end, so it is a draw.

A plays by itself until you press A or Enter. J plays ten battles at once and
tells what happened. T tells the table, and S how many cards everybody has.

You hear each card as a beep, yours first. The higher the card, the higher the
beep.

| Key | What it does |
|---|---|
| Enter or Space | The next battle, or go on with a war |
| A | Play by itself, on or off |
| J | Ten battles at once |
| T | The cards on the table |
| S | Who has how many cards |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is classic or extended.

### The classic game

- **War:** with 52 cards against the computer, until somebody has all cards

Options:

- **Computer speed:** slow; regular; fast. At first regular. How fast the game
  goes when it plays by itself. The result is the same at any speed.
- **Practice:** Which card is higher?.

### The extended games

- **War by your rules:** with up to four players and the options below
- **War of Wits:** with real choices: bid your cards for prizes

Options:

- **Computer players:** easy; regular; hard. At first regular. How well the
  computer bids in War of Wits.
- **Computer speed:** slow; regular; fast. At first regular. How fast the game
  goes when it plays by itself. The result is the same at any speed.
- **Players:** 2; 3; 4. At first 2. For War by your rules.
- **Cards face down in a war:** 1; 2; 3. At first 1. The classic game has one.
- **Cards in the deck:** 52; 32. At first 52. 32 cards start at the seven.
- **Battles at most:** no limit; 50; 100. At first 100. After the last one,
  most cards win.
- **Practice:** Which card is higher?.

## How to play the extended games

### War of Wits

This is war with thinking. You and the computer each have thirteen cards, from
ace to king. Here an ace is only 1.

A prize is turned up, worth 1 for an ace to 13 for a king. Go to a card with
Left and Right Arrow, and press Enter to bid it. The computer bids at the same
time and does not know your card.

The higher card wins the prize. After equal cards the prize stays, and the
next battle is for both. Each card can be bid only once.

After 13 battles, most points win. H reads your cards, O the computer's cards,
P the prize and what is still to come.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Enter or Space | Bid this card |
| P | The prize |
| H | Your cards |
| O | The computer's cards |
| S | Score |

### Which card is higher?

You hear two cards as beeps. The higher the card, the higher the beep. Press 1
if the first card is higher, and 2 if the second is. The cards come nearer to
each other in each round.

| Key | What it does |
|---|---|
| 1 or 2 | The first or the second card is higher |
| Q | Hear the cards again |

## Practice

Practice is in Options.

- **Which card is higher?:** ten pairs of beeps for your ear

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### War

| Control | What it does |
| --- | --- |
| A | The next battle, or go on with a war. |
| X | The cards on the table. |
| Y | Ten battles at once. |
| Left bumper | Play by itself, on or off. |
| Right bumper | Who has how many cards. |

### War of Wits

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| A | Bid this card. |
| B | The computer's cards. |
| X | Your cards. |
| Y | The prize. |
| Right bumper | Score. |

### Which card is higher?

| Control | What it does |
| --- | --- |
| B | The second card is higher. |
| X | The first card is higher. |
| Y | Hear the cards again. |
| Right stick, left and right | Choose a character. Press the stick to type it. The first or the second card is higher. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED War`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDWarSetup-<version>.exe` with Inno Setup 6. If Inno Setup is not
in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `game.py`: the rules of War and of War of Wits
- `tables.py`: keys, words and sounds, and the drill
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED War is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is a new version of a traditional game and uses
nobody's artwork or recordings.
