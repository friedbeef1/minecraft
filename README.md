# Ryan's Minecraft World

**Inspired and Created by Ryan from the Build with AI Malaysia community.**

An AnyInkling project · Mobile version created by James Yeang on Muse Spark

![Ryan's Minecraft World splash screen](https://minecraft.anyinkling.com/thumbnail.jpg)

Play it live: https://minecraft.anyinkling.com/

A voxel island adventure that runs in the browser: Skyhaven hub, a portal, six
worlds, bosses, loot, inventory, merchants, skills, music and browser
auto-save. Built mobile-first, playable in portrait and landscape, with desktop
keyboard and mouse support too.

## Screenshots

The splash painting above is the start screen in landscape. Upright, the game
uses the portrait painting. Both originals are in `assets/` as base64 text;
run `python3 restore_assets.py` to get the full-resolution WebP files, then
they display anywhere.

## Run it

Open `index.html` in a browser, or serve this folder with any static host:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

Everything the game needs is in the single `index.html`, including the splash
artwork inlined as data. No build step, no dependencies to install.

## Controls

- Phone: floating analog joystick to move (push past the ring to sprint),
  drag on the right side to look, big ATK and JUMP buttons, SKILL with cooldown
  ring, one contextual action button, 5-slot hotbar (tap a potion to heal).
- Landscape and portrait both work; rotate any time, or use Play landscape.
- Desktop: WASD to move, mouse to look (pointer lock, with drag fallback),
  click to attack.
- The splash screen is the start screen: Continue resumes the auto-saved
  game, New Game starts fresh after one confirm tap.

## Assets

The two approved splash paintings live in `assets/` as base64 text so they
survive text-only tooling. Restore the original WebP files with:

```sh
python3 restore_assets.py
```

SHA-256 of the restored files:

- `splash-landscape.webp`: `17af9abf9404955ffd9a9e6cc0a8a0cfb5cf9b7ed866a3394bd8a981e2ec92d9`
- `splash-portrait.webp`: `aa6ad8849b282591726a5334bef4e11bb7de724cc8cc73178ba646e2d6327693`

## Open source

This project is open source under the MIT licence, see `LICENSE`. Code and
assets are all here, in public. Fork it, learn from it, build your own world.

Original voxel art and lettering throughout. Not affiliated with Mojang or
Microsoft.
