//go:build windows

package ui

import (
	"os/exec"
	"syscall"

	"golang.org/x/sys/windows"
)

// detachEnmulator runs the enmulator in a process group of its own, with a
// console that has no window, so that it outlives Pinky; its own window
// shows as usual.
func detachEnmulator(cmd *exec.Cmd) {
	cmd.SysProcAttr = &syscall.SysProcAttr{
		CreationFlags: windows.CREATE_NO_WINDOW | windows.CREATE_NEW_PROCESS_GROUP,
	}
}
