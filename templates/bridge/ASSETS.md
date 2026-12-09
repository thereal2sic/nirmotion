# Bridge short: files the project must provide

The templates do not include these files. Copy them into the Remotion project before rendering.

| Path in the project | Used by | Notes |
|---|---|---|
| `public/bridge/kenney/<name>.glb` for each name below | `world.ts` (`loadKit`) | Low-poly models. Source and license: check the pack you take them from. |
| `voice/voice.wav` | `templates/audio/mix.py` | Narration, 48 kHz, 16/24/32-bit PCM. Gain only, no processing. |
| `voice/words.json` | `story.ts` timing, `mix.py` ducking | JSON list of words. Each item needs numeric `s` and `e` (start and end, in seconds). `mix.py` reads only those two keys. |

## Kenney model names

`tree_oak`, `tree_default`, `tree_detailed`, `tree_fat`, `tree_cone`, `tree-high-round`, `tree`, `plant_bushLarge`,
`plant_bushDetailed`, `plant_bush`, `hedge`, `flower_redA`, `flower_yellowA`, `flower_purpleA`, `grass_large`, `grass`,
`lily_large`, `lantern`, `cart`, `stall-red`, `stall-green`, `stall-bench`, `banner-red`, `banner-green`, `windmill`, `canoe`

## Missing models

`loadKit` stops the render with a list of the missing names. To render anyway (for example, to test the camera), set
`BRIDGE_ALLOW_MISSING_KIT=1`. The missing props are then left out of the frame.

## Audio output

`mix.py` writes to `<project>/out/audio/` and reads `voice/` from the project folder. Run it from the project root, or set
`NIRMOTION_ROOT` to that folder.
