package ui

import (
	"os"
	"os/exec"
	"strings"

	"github.com/DIYgod/pinky/cmd/pinky/locales"
)

// Laiyu's build bundles enmulator ("来娱虚拟手机"), the app that creates
// local virtual phones. When LAIYU_ENMULATOR_PATH names it, Add phone ›
// Virtual phone opens it instead of Pinky's own virtual-phone list;
// without the variable Pinky lists its own virtual phones as before.

// enmulatorEnv is the environment variable naming the bundled enmulator.
const enmulatorEnv = "LAIYU_ENMULATOR_PATH"

// enmulatorPath is the bundled enmulator's path, or "" when Laiyu did not
// bundle one (or the variable is blank).
func enmulatorPath() string {
	return strings.TrimSpace(os.Getenv(enmulatorEnv))
}

// startEnmulator opens the bundled enmulator; tests replace it.
var startEnmulator = func(path string) error {
	cmd := exec.Command(path)
	detachEnmulator(cmd)
	return cmd.Start()
}

// openVirtualPhone handles the Virtual phone tile of Add phone: with a
// bundled enmulator it opens it and goes back to the phones, with a note;
// without one it reports false and the caller shows Pinky's own list.
func (a *app) openVirtualPhone() bool {
	path := enmulatorPath()
	if path == "" {
		return false
	}
	if err := startEnmulator(path); err != nil {
		a.toasts = append(a.toasts, locales.AddPhoneVirtualEnmulatorFailed(err.Error()))
	} else {
		a.toasts = append(a.toasts, locales.AddPhoneVirtualEnmulatorOpened())
	}
	a.page = pagePhones
	return true
}
