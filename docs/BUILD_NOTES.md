# Build notes

How Ryan's Minecraft World got to v13, and the decisions worth keeping.

## Shape

- One self-contained `index.html`: voxel world, quests, combat, inventory,
  merchants, skills, music, auto-save, HUD and both splash paintings inlined.
- Deployed as a static site; any static host works. Live at
  https://minecraft.anyinkling.com/

## Mobile controls (rebuilt from scratch in v7)

Patching the old layered handlers did not work on a real phone, so phone
movement was rebuilt as one system:

- One non-passive touch manager owns every in-game touch by identifier,
  chosen once by geometry (top bar, buttons, hotbar, stick, look). One owner
  per touch, no competing pointer/touch handlers, dead touches instead of
  fights, pruning against live touches.
- Truly analog floating stick: anchors where the thumb lands, follows far
  pushes, analog direction and speed, sprint past the ring with hysteresis.
- Direct 1:1 look with one yaw/pitch gain and no smoothing timers.
- Held buttons derived from live touches each step; quick jump/attack taps
  are latched so they never get lost.
- One full reset on cancel, blur, hide, pause, resize and orientation change.
- Responsiveness retune (v12): short thumb travel to full walk and sprint,
  fast acceleration ramp, look about a third faster.

## Host gesture defences

- Pull-to-refresh shield (v10): preventDefault first thing at touchstart, a
  shield remembering every touch start-to-end across resets,
  `touch-action: none` and `overscroll-behavior: none` across the game
  surface, document cannot scroll while playing. Inside an app webview the
  host may still claim the gesture; in a real browser it does not.
- Landscape fail-safe (v9): no host fullscreen request and no transformed
  page body inside an app webview; an ordinary stage turns sideways, the
  back-to-upright button stays outside it, and a watchdog verifies the stage
  covers the screen and auto-recovers upright if it ever cannot.

## Start screen (v11 to v13)

- Two approved splash paintings, portrait upright and landscape sideways,
  shown whole over a blurred copy of themselves so title and credits never
  crop. The painting is the one and only start screen.
- First player sees the painted PLAY. With a save, big CONTINUE naming the
  saved place plus smaller NEW GAME with one confirm tap. Auto-save runs
  during play; splash assets leave the page once Play is tapped.

## Credits

Inspired and Created by Ryan from the Build with AI Malaysia community.
An AnyInkling project · Mobile version created by James Yeang on Muse Spark.
