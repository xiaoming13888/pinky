# Laiyu's fork

This checkout is Laiyu's fork of DIYgod/pinky, the phone manager Laiyu
bundles as "来娱手机" (beta.121). Upstream is `DIYgod/pinky`; this fork
lives at `xiaoming13888/pinky`. What it changes from upstream, and why:

## Brand: 来娱手机, Laiyu's icon

- The main window's title, the app name (`mygo.App.SetName`, both call
  sites), the sidebar's brand and the tray tooltip all say 来娱手机
  (`ui/run.go`, `cmd/pinky/running.go`, `ui/view.go`, `ui/flyout.go`).
  The tray menu's "Open Pinky" and its tooltip with a count are the
  `flyoutOpenPinky` / `flyoutTrayTooltip` catalog entries, in all three
  languages.
- The icons are Laiyu's: every raster icon is resized from Laiyu's icon
  (`#FF7051` field, white L with its smile, white play triangle), the
  SVGs redraw the same mark, and the tray template is the mark as a black
  silhouette. `scripts/laiyu-icons.py` regenerates them all. The
  sidebar shows the app icon PNG itself (`assets.Icon256`), not a
  redrawn SVG, so `assets/svg/pinky-32.svg` and `assets.Logo` are gone.
  `assets/BRAND.md` and `brand/README.md` describe the new set.
- Deliberately unchanged: the module path (`github.com/DIYgod/pinky`),
  the MCP server name, package names, config directories, the CLI's
  `pinky` spelling, and the in-copy mentions of Pinky in the catalogs
  (renaming hundreds of sentences in three languages is churn without a
  user-visible gain; the surfaces above are what the person sees). The
  phone-side companion app stays Pinky's too: the fork does not rebuild
  it, so copy about opening Pinky on the phone (`phoneTasksAndroid`)
  still says Pinky, and means the companion.
  The watermelon selection bar and focus ring are upstream's UI accents,
  kept as they were.

## Updates: off, twice over

- The update feed points at this fork (`internal/update`: `Repo` is
  `xiaoming13888/pinky`), never at upstream, and the app's updater is
  left out (`cmd/pinky/app.go` passes `Updates: nil`; Settings shows
  only the version line). Laiyu ships this build's updates itself.
- The build's version carries a `-laiyu` suffix
  (`2026.1209.1-laiyu`), which `update.Parse` does not read, so even the
  daemon's check treats it as a development build that never updates.
- The agent bundle's install pointers and the iPhone kit URL point at
  the fork's releases too (`internal/agents/bundle.go`,
  `internal/driver/ios/appinstall.go`). The fork publishes no releases,
  so those links answer 404 until Laiyu publishes one.

## Virtual phone opens enmulator

- `LAIYU_ENMULATOR_PATH` names the bundled enmulator ("来娱虚拟手机").
  With it set, Add phone › Virtual phone launches that binary in a
  session of its own (`ui/enmulator.go`, detached per platform) and goes
  back to the phones with a note; Pinky's own virtual-phone list never
  shows. Without it, the tile works as upstream: the list of the
  computer's Simulators and emulators. Tests: `ui/enmulator_test.go`
  (the env-var gating, the launch, the failure note, and the click
  itself through `TestAddVirtualPhoneEnmulator`).

## Builds

- `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -ldflags
  "-X main.version=2026.1209.1-laiyu" -o
  build/pinkyctl-windows-amd64-laiyu.exe ./cmd/pinky` — the plain
  cross-compile, as the earlier upstream `pinkyctl-windows-amd64.exe`
  was built. The Windows GUI still needs the four FFmpeg 9 DLLs beside
  the exe (as upstream's did).
- The fork never tags or releases through upstream's pipeline
  (`scripts/release.sh`): beta packaging takes the binary and the commit.
