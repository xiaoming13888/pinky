# Laiyu icon set

Laiyu's icon: a white L with its smile and a white play triangle, on an
orange (`#FF7051`) rounded square. The L is Laiyu's mark; the triangle is
the play button. This fork's icons are Laiyu's, not Pinky's: every raster
file below is resized from Laiyu's icon, and the SVGs redraw the same
mark. Regenerate them with `scripts/laiyu-icons.py`.

The desktop client embeds three of these files through `assets.go`:
the tray template, the 32 px icon (the Windows and Linux tray icon) and
the 256 px icon (window icons, and the sidebar's logo).

## Source SVGs (`svg/`)

| File | Use |
| --- | --- |
| `pinky-icon-1024.svg` | Full-bleed master, opaque, no corner mask. Source for store art, iOS-style exports and Icon Composer layers. |
| `pinky-macos-1024.svg` | macOS app icon: the 1024 px master. |
| `pinky-windows-256.svg` | Windows app icon, 256 canvas. |
| `pinky-linux-128.svg` | Linux app icon (hicolor `scalable`). |
| `pinky-android-foreground.svg`, `pinky-android-background.svg` | Android adaptive icon layers (108 dp canvas). Upstream Pinky's; the fork does not build the companion app. |
| `pinky-16.svg` | Redrawn on the pixel grid for favicons and small sizes. |
| `pinky-menubar-template.svg` | macOS menu bar template image, 18 × 18 pt, black and alpha only (the system tints it). |

`svg/pinky-32.svg` is gone: the sidebar shows the app icon PNG now
(`assets.Icon256`), so the 32-point SVG has no consumer left.

## Exports

| File | Contents |
| --- | --- |
| `icon/Pinky.icns` | macOS app icon, 16 to 1024 px (@1x and @2x), built from Laiyu's 1024 px icon with the same element list mygo's pngToICNS writes; `mygo build` uses it (`macos.icon`). |
| `icon/pinky-macos-1024.png` | The macOS icon at 1024 px, the PNG `mygo build` turns into the Windows and Linux icons. |
| `icon/pinky-ios-1024.png` | The iPhone helper's icon at 1024 px, full bleed and opaque (iOS masks the corners). Pinky embeds it on macOS (`assets.IOSIcon`) and compiles it with `actool` into the WebDriverAgent helper it builds, which then shows as Pinky Helper with this icon. |
| `icon/pinky.ico` | Windows icon: 16, 24, 32, 48, 64, 128, 256 px PNG frames. |
| `icon/hicolor/` | `<size>/apps/pinky.png` for 16 to 512 px, plus `scalable/apps/pinky.svg`, for Linux icon themes. The 32 px one is the tray icon on Windows and Linux. |
| `tray/pinkyTemplate.png`, `pinkyTemplate@2x.png`, `pinkyTemplate.svg` | macOS status item image: the mark as a black silhouette. The `Template` suffix makes AppKit treat it as a template image. |

All PNGs were resized from Laiyu's icon with `scripts/laiyu-icons.py`
(Lanczos), except `icon/pinky-ios-1024.png`, which has no transparency:
iOS fills an icon's transparent pixels with black.

## Palette

| Role | Value |
| --- | --- |
| Field (dominant) | `#FF7051` |
| Mark | `#FFFFFF` (the L, its smile, the play triangle) |

The client's watermelon selection bar and focus ring (`#EE4D6C` /
`#FF8A9B`) are upstream Pinky's UI accents, kept as they were; how the
client keeps them apart from the amber of "Needs you" and the red of
"Stop" is in `docs/notes/client.md`.

## README images (`readme/`)

| File | Contents |
| --- | --- |
| `readme/hero.png` | Pinky's window (1760 × 1100) during a real Claude Code run on an Android 16 emulator: the Send tap waits for approval. On the lemon field. |
| `readme/demo.gif` | The same run, about 12 s: the reply is typed, the Send waits, it is allowed and sent. |
| `readme/social-preview.png` | The repository's social preview (1280 × 640). GitHub reads it only from Settings › General › Social preview, so upload it there. |

They are upstream Pinky's captures, kept as they were; the fork did not
re-shoot them. They were made from captures of the e2e build taken
through MyGo's automation socket, with the launch materials' scripts
(kept outside the repository).
