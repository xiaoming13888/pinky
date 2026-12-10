//go:build !windows

package ui

import (
	"os/exec"
	"syscall"
)

// detachEnmulator runs the enmulator in a session of its own, so that it
// outlives Pinky and gets none of its signals.
func detachEnmulator(cmd *exec.Cmd) { cmd.SysProcAttr = &syscall.SysProcAttr{Setsid: true} }
