# Laiyu icon set

Laiyu's icon: a white L with its smile and a white play triangle, on an
orange (`#FF7051`) rounded square. The L is Laiyu's mark; the triangle is
the play button. This fork's icons are Laiyu's, not Pinky's: every raster
file below is resized from Laiyu's icon, and the SVGs redraw the same
mark. Regenerate them with `scripts/laiyu-icons.py`.

Status: Laiyu's mark, redrawn from its icon; upstream Pinky's phone
character is gone from the app.

## Source SVGs

| File | Use |
| --- | --- |
| `pinky-icon-1024.svg` | Full-bleed master, opaque, no corner mask. Source for store art, iOS-style exports and Icon Composer layers. |
| `pinky-macos-1024.svg` | macOS app icon: the 1024 px master. |
| `pinky-windows-256.svg` | Windows app icon, 256 canvas. |
| `pinky-linux-128.svg` | Linux app icon (hicolor `scalable`). |
| `pinky-android-foreground.svg`, `pinky-android-background.svg` | Android adaptive icon layers (108 dp canvas). Upstream Pinky's; the fork does not build the companion app. Import with Android Studio's Image Asset tool. |
| `pinky-32.svg`, `pinky-16.svg` | Redrawn on the pixel grid for favicons, tray icons and small Windows and Linux sizes. |
| `pinky-menubar-template.svg` | macOS menu bar template image, 18 x 18 pt, black and alpha only (the system tints it). |
| `pinky-preview.png` | Upstream Pinky's preview at real sizes on light and dark backgrounds; the fork did not re-shoot it. |

## Exports (`export/`)

| File | Contents |
| --- | --- |
| `Pinky.icns`, `Pinky.iconset/` | macOS app icon, 16 to 1024 px (@1x and @2x), built from Laiyu's 1024 px icon. |
| `pinky.ico` | Windows icon: 16, 24, 32, 48, 64, 128, 256 px PNG frames. |
| `favicon.ico`, `apple-touch-icon.png` | Web: 16 + 32 px favicon; 180 px opaque touch icon. |
| `linux/hicolor/` | `<size>/apps/pinky.png` for 16 to 512 px, plus `scalable/apps/pinky.svg`. Copy into `/usr/share/icons/hicolor` (or the app's own icon theme dir). |
| `menubar/pinkyTemplate.png`, `pinkyTemplate@2x.png`, `pinkyTemplate.svg` | macOS status item image: the mark as a black silhouette. The `Template` suffix makes AppKit treat it as a template image. |

All PNGs were resized from Laiyu's icon with `scripts/laiyu-icons.py`.

## Palette

| Role | Value |
| --- | --- |
| Field (dominant) | `#FF7051` |
| Mark | `#FFFFFF` (the L, its smile, the play triangle) |

## Construction notes

- The mark is Laiyu's icon, redrawn on a 32-point grid from its
  measurements (orange field `#FF7051`, white L with its smile, white
  play triangle); the raster files are the icon itself, resized.
- The menu bar template is the mark as a black silhouette: the L, its
  smile and the play triangle, no field.
- No text, no trademark-like monogram, no platform logos.

## Explorations

`explorations/` keeps the palette rounds that led upstream Pinky here
(8 fields, 6 pinks on lemon, 5 oranges with a yellow ring), as comparison
PNGs and per-option macOS SVGs. They are upstream's, kept as they were.
