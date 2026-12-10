package ui

import (
	"errors"
	"testing"

	"github.com/DIYgod/pinky/ui/fakeapi"
)

// TestEnmulatorPath reads LAIYU_ENMULATOR_PATH, blank when unset.
func TestEnmulatorPath(t *testing.T) {
	t.Setenv(enmulatorEnv, "")
	if got := enmulatorPath(); got != "" {
		t.Fatalf("enmulatorPath = %q, want empty", got)
	}
	t.Setenv(enmulatorEnv, "  /opt/laiyu/enmulator/Enmulator  ")
	if got := enmulatorPath(); got != "/opt/laiyu/enmulator/Enmulator" {
		t.Fatalf("enmulatorPath = %q", got)
	}
}

// TestOpenVirtualPhoneEnmulator opens the bundled enmulator instead of the
// list, and goes back to the phones with a note.
func TestOpenVirtualPhoneEnmulator(t *testing.T) {
	ta := newTestApp(t, fakeapi.OnePhone)
	ta.page = pageAddPhone
	ta.add.reset(ta.app)
	t.Setenv(enmulatorEnv, "/opt/laiyu/enmulator/Enmulator")
	var started string
	old := startEnmulator
	startEnmulator = func(path string) error { started = path; return nil }
	t.Cleanup(func() { startEnmulator = old })
	if launched := ta.openVirtualPhone(); !launched {
		t.Fatal("openVirtualPhone did not launch the enmulator")
	}
	if started != "/opt/laiyu/enmulator/Enmulator" {
		t.Fatalf("started %q", started)
	}
	if ta.page != pagePhones {
		t.Fatalf("page = %v, want phones", ta.page)
	}
	if len(ta.toasts) != 1 {
		t.Fatalf("toasts = %q", ta.toasts)
	}
}

// TestOpenVirtualPhoneFallback keeps the list when no enmulator is bundled.
func TestOpenVirtualPhoneFallback(t *testing.T) {
	ta := newTestApp(t, fakeapi.OnePhone)
	t.Setenv(enmulatorEnv, "")
	called := false
	old := startEnmulator
	startEnmulator = func(path string) error { called = true; return nil }
	t.Cleanup(func() { startEnmulator = old })
	if launched := ta.openVirtualPhone(); launched {
		t.Fatal("openVirtualPhone launched without an enmulator")
	}
	if called {
		t.Fatal("startEnmulator ran without an enmulator")
	}
}

// TestOpenVirtualPhoneFailed still leaves the list when the enmulator
// could not start, with a note saying why.
func TestOpenVirtualPhoneFailed(t *testing.T) {
	ta := newTestApp(t, fakeapi.OnePhone)
	t.Setenv(enmulatorEnv, "/opt/laiyu/enmulator/Enmulator")
	old := startEnmulator
	startEnmulator = func(path string) error { return errors.New("file does not exist") }
	t.Cleanup(func() { startEnmulator = old })
	if launched := ta.openVirtualPhone(); !launched {
		t.Fatal("openVirtualPhone did not handle the failure")
	}
	if ta.page != pagePhones || len(ta.toasts) != 1 {
		t.Fatalf("page = %v, toasts = %q", ta.page, ta.toasts)
	}
}

// TestAddVirtualPhoneEnmulator opens the bundled enmulator from Add phone ›
// Virtual phone instead of Pinky's own list.
func TestAddVirtualPhoneEnmulator(t *testing.T) {
	ta, tt := addVirtualApp(t)
	t.Setenv(enmulatorEnv, "/opt/laiyu/enmulator/Enmulator")
	old := startEnmulator
	started := ""
	startEnmulator = func(path string) error { started = path; return nil }
	t.Cleanup(func() { startEnmulator = old })
	tt.Frame()
	if err := clickInView(tt, "Virtual phone"); err != nil {
		t.Fatal(err)
	}
	tt.Frame()
	if started == "" {
		t.Fatal("clicking Virtual phone did not start the enmulator")
	}
	if ta.page != pagePhones {
		t.Fatalf("page = %v, want phones", ta.page)
	}
}
