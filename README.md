# mc.dras.hu modpack

A small [packwiz](https://packwiz.infra.link/) modpack for a private Minecraft server: Minecraft 1.20.1, Forge
47.4.20, Create with its addons, Ad Astra, Immersive Engineering, Alex's Mobs, L_Ender's Cataclysm and Biomes O'
Plenty, plus a layer of stability fixes.

The repository holds only metadata and files written for this pack: every mod is a `.pw.toml` that points at the
author's own download (CurseForge CDN or Modrinth), checked by its hash. No mod jar and no file of another modpack is
stored here.

## Playing

The server and every client read the same `pack.toml`, so they always run the same mods.

**Phone setup page: <https://mc.dras.hu/>** (the launcher download with an optional Obtainium link for its updates, and the profile link).

| where | how |
|---|---|
| PC, Steam Deck | [Prism Launcher](https://prismlauncher.org/) profile with [packwiz-installer](https://github.com/packwiz/packwiz-installer) as its pre-launch command: `"$INST_JAVA" -jar packwiz-installer-bootstrap.jar -g <pack.toml URL>`; it updates the mods on every start |
| Android | [Amethyst::Dras](https://github.com/andras-tim/Amethyst-Android/tree/dras) (an Amethyst fork with packwiz support): open `amethyst://profile/import?url=<pack.toml URL>`; the pack is synced on every Play. `tools/phone-qr.py` shows a QR code for the APK and one for this link |
| server | [itzg/minecraft-server](https://github.com/itzg/docker-minecraft-server) with `TYPE=FORGE`, the versions of `pack.toml`, and `PACKWIZ_URL=<pack.toml URL>` |

Released pack for the launchers: `https://mc.dras.hu/pack/pack.toml`, published from the latest GitHub release. The
launcher profiles have their own files under `https://mc.dras.hu/profiles/<launcher>/`: the Prism zip
(`prism/mc-dras-hu.zip`; Prism suggests the file name as the profile name) and `amethyst/mc-dras-controls.json`, the
touch layout of Amethyst::Dras. Its buttons carry icons and show only where they are
of use: none while the game loads, in menus only Menu, View, Mouse, Shift, Use, Pick and the keyboard. A View eye switches
between the everyday buttons and all of them, and hides them on a long press. A drag that starts on Attack, Use or Jump
keeps the button down and turns the camera, and the other buttons on that side fade so the finger presses none of them.
An invisible Map button (`J`) lies over the JourneyMap minimap. The layout sets how each button behaves (the fields are
in the Amethyst::Dras README); an older launcher ignores what it does not know. It is not a game file, so packwiz
ignores it; the site publishes it from the release or, on a manual run, from `main`. The logo,
`branding/profile-icon.png`, is published once, as `https://mc.dras.hu/assets/icons/logo.png`, for the pages and the
Amethyst profile; the site's styles, script and icons are under `assets/` too.

Pack URLs (GitHub raw): `https://raw.githubusercontent.com/andras-tim/mc-dras-modpack/<tag>/pack.toml`. The server
pins a release tag (`1.20.1-<n>`); clients follow the latest release, published after the server runs it.

On Android the first start takes three steps, all expected: Play downloads the mods (about 210 MB); the Forge
installer runs and the app closes without a message (the launcher runs Java in its own process and exits after
every Java program); Play again downloads Minecraft itself once (about 700 MB) and starts the game. Later starts only
fetch what changed.

## What is in the pack

| group | mods |
|---|---|
| Create | Create, Connected, Deco, Easy Structures, Enchantment Industry, Interiors, New Age, Optical, Prismatic Shine, Repair (fixes of Create backported from its 1.21.1 line, JourneyMap's train map), Steam 'n' Rails, Dynamic Village |
| space | Ad Astra, Create: Ad Astra Compatibility, Create Planetary Tweaks |
| industry | Immersive Engineering, Immersive Fixes |
| world and mobs | Alex's Mobs, L_Ender's Cataclysm, Biomes O' Plenty |
| tools | Just Enough Items, JourneyMap, Patchouli, Almost Unified, Statboard, Jade and Jade Addons (what the crosshair points at, Create details included), Inventory HUD+ (the worn armor and the hands' items on the screen), ClientSort (sorts a chest or the inventory), WorldEdit and WorldEdit CUI (world editing for an op, the selection drawn) |
| stability, server and both sides | AllTheLeaks, Clumps, Cupboard, DEUF, Dimensional Sync Fixes, Feature Recycler, FerriteCore, Load My F***ing Tags, ModernFix, NaNny Reforked, Neruina, Packet Fixer, spark, Structure Essentials, Structure Layout Optimizer |
| client only | Embeddium, ImmediatelyFast, fix GPU memory leak, Controllable::Dras (our fork of Controllable), Controlling |
| libraries | Botarium, Citadel, Cloth Config, Curios API, Framework, GeckoLib, GlitchCore, Lionfish API, Paxi, Puzzles Lib, Resourceful Config, Resourceful Lib, Searchables, TerraBlender, YUNG's API |

Earth is harmless: the pack has no air or temperature mechanic there. Ad Astra's planets and orbits are dangerous:

| place | air | temperature | what you need |
|---|---|---|---|
| Earth | yes | 15 °C | nothing |
| Glacio | yes | -20 °C | not tested |
| Moon, Mars | no | -173 °C, -65 °C | space suit with oxygen |
| Mercury, Venus | no | 167 °C, 464 °C | netherite or jet suit with oxygen |
| orbits | no | -270 °C | space suit with oxygen |

Statboard records every player's statistics on the server and shows them with leaderboards: `B` (on phones the Stats
button of the touch layout), or `/stats` in the chat. Its optional PixelView2 interface runs only on Windows, so it is
not in the pack; the dashboard uses the vanilla interface.

Gamepads (Xbox and the like) work through [Controllable::Dras](https://github.com/andras-tim/Controllable), our fork of
Controllable that also runs on Android launchers. Defaults of a new install: D-pad left opens the map, D-pad right the
radial menu (chat, Curios, Statboard, advancements, Controllable settings), D-pad up switches the camera, D-pad down drops
the item; the stick clicks sprint and sneak, `B` goes back on every screen. Everything can be changed in Controllable's
settings.

## Settings

Only the changed keys are in `config/`; everything else is each mod's default.

| file | setting | why |
|---|---|---|
| `create_new_age-common.toml` | `maxPathfindingDepth = 32` | as in the reference pack |
| `alexsmobs.toml` | `transmutingExperienceCost = 25`, `mimicreamRepair = false` | as in the reference pack |
| `lmft.json` | `disableIngameError = true` | as in the reference pack |
| `modernfix-mixins.properties` | `dynamic_resources`, `faster_item_rendering` on; branding, the missing-mods warning and `release_protochunks` off | as in the reference pack |
| `packetfixer.properties` | larger packet sizes, as in the reference pack; `timeout = 15` | see below |
| `jei/jei-client.ini` | `LowMemorySlowSearchEnabled = true` | saves memory on phones |
| `fml.toml` | `maxThreads = 1`: Forge builds the mods one at a time; the whole file, as Forge writes it, without `preserve` | Steam 'n' Rails and createprism load Create's registry classes from their own constructor thread, which randomly loses Create items: a crash at startup or a failed join ([Create#8825](https://github.com/Creators-of-Create/Create/issues/8825)). Not `preserve`, so it replaces the file Forge already wrote |
| `statboard-client.toml` | `guiScale = 1.5` (`preserve`) | the default 2.5 cuts the dashboard off on a phone |
| `inventoryhud-client.toml` | the inventory panel and the potion list off, the armor panel stays (`preserve`) | |
| `journeymap/config/6.0/journeymap.waypoint.config` | death waypoints removed when you get back to them, players listed among the waypoints, the icon of a waypoint shown only near the crosshair, like its label (`preserve`) | waypoints in the middle of the screen covered the view |
| `journeymap/config/6.0/journeymap.fullmap.config` | no grid on the full-screen map (`preserve`) | |
| `journeymap/config/6.0/journeymap.minimap.config` | minimap preset 1: dimension and game time above the map, location and light level below it (`preserve`) | both presets have two lines above the map, so the map sits at the same place in both, under the touch layout's Map button |
| `journeymap/config/6.0/journeymap.minimap2.config` | minimap preset 2: square, its map at the place and size of the round preset 1; FPS and game time above it, location and region below it (`preserve`) | an advanced view; both preset files set `active`, JourneyMap reads a missing one as off |
| `controllable/bindings.properties` | pick block unbound (`preserve`) | D-pad left is free for the map |
| `controllable/key_adapters.properties` | JourneyMap's map on D-pad left, ClientSort's sort on View, Statboard and Curios for the radial menu (`preserve`) | View does nothing else on a screen; sorting with it needs Controllable::Dras with mouse buttons in its key adapters |
| `clientsort-server.json` | the server checks every sort and turns sorting off for a container that comes out different; no sorting in the Create and Immersive Engineering toolboxes (`preserve`) | the toolboxes lost or duplicated items with sorting mods; the check is off by default since ClientSort 2.1.5 |
| `controllable/radial_menu_items.json` | chat, Curios, Statboard, advancements, Controllable settings (`preserve`) | screenshot and fullscreen are no use on a phone |
| `options.txt` | view and simulation distance 6, fast graphics, minimal particles, 60 FPS limit; key bindings below | defaults of a new install; the `version:` line keeps Minecraft from dropping the file as broken |
| `servers.dat` | the server in the multiplayer list, written by `tools/servers-dat.py`; not `preserve`, so a change of the address reaches every install; a player's own entries are lost when it is replaced |
| `paxi/datapacks/mc-dras-fixes/` | disables Ad Astra's 7 Create crushing recipes that collide with `create_ad_astra_compat` and `cp_tweaks` | one recipe per ore |

Key bindings of a new install: every mod keeps its own defaults, as in large packs, except where two bindings share a
key in the game. Forge fires every binding on a pressed key, so a shared key does two things at once.

| binding | default | in the pack | why |
|---|---|---|---|
| JourneyMap: create waypoint | `B` | none | `B` opens Statboard; the full-screen map still creates waypoints on `B` |
| JourneyMap: toggle entity names | `G` | none | `G` opens the Curios inventory |
| Load and Save Hotbar Activator | `X`, `C` | `H`, `K` | `X` and `C` are Cataclysm armor abilities; `H` and `K` sit at the same place on Hungarian and US keyboards, and do nothing without a number key |

Shared keys left as they are: `S` (Immersive Engineering's magnet equip is a double tap of walk back by design: it
pulls a magnet-upgraded shield into the off hand), `V` (Ad Astra suit flight, Cataclysm boots: both are boots), and the
keys of JEI and the full-screen map, which work on their own screens only. Controlling (in the pack) lists the
conflicts in the Controls screen.

## Known limitations

- **Create items lost at startup** ([Create#8825](https://github.com/Creators-of-Create/Create/issues/8825), open;
  Create 6.0.8, Steam 'n' Rails 1.7.3, createprism 1.1.0). Forge builds the mods in parallel by default, and Rails and
  createprism initialize Create's registry classes from their own thread while Create fills the same unsynchronized
  Registrate. Some starts then lose a Create item: a crash at startup ("Registry entry not present: create:..."), a
  failed join ("Failed to synchronize registry data"), and on a server an item that a saved world would drop. The pack
  works around it with `maxThreads = 1` in `config/fml.toml` (2-4 s slower start); Create's maintainers expect no fix
  for the 1.20.1 versions.
  - Keep `config/fml.toml` while #8825 is open, and while any mod in the pack still initializes Create's classes in its
    constructor: before removing it, check #8825 and the changelogs of Create, Rails and createprism, and run
    `tools/ctor-graph.py` on each Create addon.
  - Before adding a Create addon, run `tools/ctor-graph.py` on it: one that initializes `AllBlocks`, `AllItems` or
    another Create holder class from its constructor needs `maxThreads = 1` too.
- **Ad Astra space stations** (1.15.21): an orbit is empty until you build a station from the rocket's planet screen:
  choose the planet, then the `+` next to "Space Stations", with the materials in your inventory (Earth: 64 iron plates,
  32 steel ingots, 32 desh ingots, 32 desh plates). The `+` builds at once and takes you there. Choosing "Land" without
  a station leaves you floating in empty space.
  - You arrive in a lander: **hold space from about 240 blocks on** and keep holding until it stops, or it explodes on
    the station and you die. The station is below your arrival point, so keep flying straight down.
  - A rocket can miss a freshly built station and leave you floating, mostly when the station is the first place you
    visit in space ([#475](https://github.com/terrarium-earth/Ad-Astra/issues/475), open). Visit the orbit once
    before building it. When it happens, the station's coordinates are in the planet screen's tooltip ("Land on space
    station in … at [x, z]"): fly there in creative, or `/tp @s <x> <y> <z>` inside the orbit dimension.
  - Only the owner can land on a station. Argonauts parties would share it, but that does not work on a dedicated
    server ([#535](https://github.com/terrarium-earth/Ad-Astra/issues/535),
    [#762](https://github.com/terrarium-earth/Ad-Astra/issues/762), open), so it is not in the pack.
- **Create Repair** (1.3.0): Tree Fertilizer can duplicate saplings
  ([Repair#19](https://github.com/VoidLeech/Repair/issues/19), open, a partial fix is not released yet). On JourneyMap
  6.0.x the tooltip of a train or station on the full-screen map is missing or off the mouse. Mixin Booster, listed as
  its dependency on CurseForge only, is left out: without it only the enchantment glint of the backtank is not fixed.

## Layout

| path | what |
|---|---|
| `pack.toml`, `index.toml` | pack name, version, Minecraft and Forge version; the list of files with their hashes |
| `mods/*.pw.toml` | one per mod: download URL, hash, side (`both`, `client`, `server`) |
| `config/` | only the keys we change: the mods add the rest with their defaults, so a mod update keeps its new defaults |
| `config/paxi/datapacks/mc-dras-fixes/` | our datapack, Paxi loads it into every world: drops Ad Astra's crushing recipes that collide with `create_ad_astra_compat` and `cp_tweaks` |
| `options.txt` | first-start graphics defaults (`preserve`: never overwrites a player's settings) |
| `prism/` | settings of a new PC install: `instance.cfg` (memory, pre-launch command), `options.txt` (view distance 10) |
| `branding/` | the profile icon |
| `docs/index.html` | template of the setup site for phones and PCs |
| `docs/parts/` | step templates of the site (`step-download`, `step-apk`, `step-link`, `step-login`) and the Android install help they share, used as `<x-NAME>` tags in the template |
| `docs/icons/` | app icons of the site's choices, published under `assets/icons/`: `obtainium.svg` from [Obtainium](https://github.com/ImranR98/Obtainium) (`assets/graphics/icon.svg`, GPL-3.0; its `viewBox` cropped to the drawing), `launcher-amethyst.webp` is the foreground layer of the [Amethyst::Dras](https://github.com/andras-tim/Amethyst-Android) launcher icon (`mipmap-xxhdpi/ic_launcher_foreground.webp`, LGPL-3.0), trimmed and scaled to 96 px, `launcher-prism.svg` from [Prism Launcher](https://github.com/PrismLauncher/PrismLauncher) (`program_info/org.prismlauncher.PrismLauncher.svg`, GPL-3.0) |
| `tools/site.py` | builds the site with its QR codes and the Prism zip; CI publishes it on GitHub Pages from `main` |
| `tools/ctor-graph.py` | lists the Create classes a mod's constructor initializes on its own thread; run it on a new Create addon before adding it (see `config/fml.toml` above) |
| `tools/` | maintenance scripts |

## Differences from the reference pack

The pack follows SteamPunk [LPS] v19 in mod versions and settings where it has the same mods, with its own files and
these differences:

| topic | difference | why |
|---|---|---|
| map | JourneyMap instead of Xaero's | the players' choice |
| Immersive Engineering + Immersive Fixes | added | more industry |
| Almost Unified | added, default config | Immersive Engineering, Ad Astra and Create add the same materials |
| Thin Air, Create Air | left out | no suffocation on Earth |
| FullStack Watchdog | left out | server-only, but declares no `displayTest`: every client sees a red "Incompatible" mark |
| WorldEdit CUI | added, on the server too | client-only, but declares no `displayTest`: with the server lacking it, every client sees the red mark |
| Ad Astra temperature | stays on | the reference turned it off for Cold Sweat, which we do not have; planets stay dangerous, Earth is normal |
| Packet Fixer `timeout` | 15 instead of 120 | it also sets the keep-alive period: with 120 the server sends none for 2 minutes, and a client on the death screen, which sends nothing, is dropped after 30 s |
| monorail recipe | stays enabled | no known bug behind the reference's ban |
| Alex's Mobs start book | stays | useful for new players |
| Embeddium | added | chunk rendering on phones; Flywheel declares support for it |
| versions | 9 mods are newer | fixes, see the changelogs of those mods |
