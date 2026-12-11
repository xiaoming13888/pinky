package ui

import (
	"testing"

	"github.com/DIYgod/pinky/internal/driver"
	"github.com/DIYgod/pinky/internal/gateway"
	"github.com/DIYgod/pinky/ui/fakeapi"
)

// TestAutoSelectNewVirtualPhone: when a virtual phone starts while Pinky
// runs, its page pops up at once instead of waiting for the person to
// find it in the sidebar.
func TestAutoSelectNewVirtualPhone(t *testing.T) {
	ta := newTestApp(t, fakeapi.OnePhone)
	ta.sync() // first refresh: only the physical phone
	if ta.sel == "" {
		t.Fatal("the physical phone was not selected on the first refresh")
	}
	const emu = "emulator-5554"
	if err := ta.api.StartVirtual(t.Context(), driver.Android, "Pixel_9_API_36"); err != nil {
		t.Fatal(err)
	}
	ta.api.BootVirtual()
	ta.waitFor(t, "the emulator selected", func() bool { return ta.sel == emu })
	if ta.page != pagePhones {
		t.Errorf("page is %v, want the Phones page", ta.page)
	}
}

// TestAutoSelectIgnoresPhysicalPhone: a physical phone appearing does not
// steal the selection, and a virtual phone that went away and came back
// pops up again.
func TestAutoSelectIgnoresPhysicalPhone(t *testing.T) {
	ta := newTestApp(t, fakeapi.NoPhones)
	ta.loaded = true
	physical := func(id, name string) gateway.DeviceView {
		return gateway.DeviceView{Info: driver.Info{ID: id, Name: name, Platform: driver.Android, State: driver.StateOnline}, Status: gateway.DeviceIdle}
	}
	virtual := func(id, name string) gateway.DeviceView {
		return gateway.DeviceView{Info: driver.Info{ID: id, Name: name, Platform: driver.Android, State: driver.StateOnline, Virtual: true}, Status: gateway.DeviceIdle}
	}
	ta.devices = []gateway.DeviceView{physical("pixel-9", "Pixel 9")}
	ta.afterRefresh(false)
	if ta.sel != "pixel-9" {
		t.Fatalf("sel is %q, want the physical phone", ta.sel)
	}
	ta.devices = append(ta.devices, physical("pixel-8", "Pixel 8"))
	ta.afterRefresh(false)
	if ta.sel != "pixel-9" {
		t.Errorf("a new physical phone moved the selection to %q", ta.sel)
	}
	ta.devices = append(ta.devices, virtual("emulator-5554", "Pixel 9 API 36"))
	ta.afterRefresh(false)
	if ta.sel != "emulator-5554" {
		t.Errorf("a new emulator did not pop up: sel is %q", ta.sel)
	}
	ta.devices = ta.devices[:2]
	ta.afterRefresh(false)
	ta.devices = append(ta.devices, virtual("emulator-5554", "Pixel 9 API 36"))
	ta.afterRefresh(false)
	if ta.sel != "emulator-5554" {
		t.Errorf("a returning emulator did not pop up again: sel is %q", ta.sel)
	}
	// The Add phone page starts virtual phones itself and shows them
	// running there, with an Open button: a new emulator there does not
	// yank the person away to the Phones page.
	ta.page = pageAddPhone
	ta.sel = "pixel-9"
	ta.devices = ta.devices[:2]
	ta.afterRefresh(false)
	ta.devices = append(ta.devices, virtual("emulator-5554", "Pixel 9 API 36"))
	ta.afterRefresh(false)
	if ta.sel != "pixel-9" || ta.page != pageAddPhone {
		t.Errorf("a new emulator on the Add phone page moved the selection to %q on page %v", ta.sel, ta.page)
	}
}
