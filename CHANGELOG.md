# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.2.0, 31 December 2026

- Grave, the key above Tab, says the last message again. Backspace still does
  it too.

## 1.1.0, 31 December 2026

- **Game controllers are now off until you turn them on.** If you play with a
  controller, turn on Game controllers in Settings. You need the keyboard for
  that once. While it is off, the game does not look for controllers at all.
- The game can look for a new version and install it. Choose Check for updates
  in the main menu. It looks by itself only if you turn that on in Settings.
- If the game stops with an error or does not answer any more, it writes a
  report. You can read it, save it, email it or delete it. Your name, your
  files and other personal information are not in it, and nothing is sent
  until you send it yourself.
- Inside LED Games, the game follows the Settings of LED Games, until you
  change a line in the game itself.
- A problem with a screen reader or a controller no longer ends the game. A
  controller that nobody used can be taken away without stopping the game, and
  one that vibrates too slowly is left alone.
- The game also starts when Windows lists no screen.

## 1.0.0, 30 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- War for you and up to three computer players
- Each card is a beep, so you hear who wins
- It can play by itself, or ten battles at once
- War of Wits, where you choose your cards
- A drill for your ear
- Speech through JAWS, NVDA, other screen readers or Windows
- Practice, sound lessons and a sound quiz
- Open source under the MIT License
- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.
