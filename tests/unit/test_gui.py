"""Test GUI form collection without opening a window."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

gi = pytest.importorskip("gi")
try:
    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
except ValueError:
    pytest.skip("GTK4 or Libadwaita is unavailable", allow_module_level=True)

from wifi_hotspot.gui.app import HotspotWindow  # noqa: E402


@pytest.mark.parametrize("channel", [0, 9])
def test_collect_overrides_preserves_channel_choice(channel: int) -> None:
    selected = SimpleNamespace(get_selected=lambda: 0)
    text = SimpleNamespace(get_text=lambda: "")
    switch = SimpleNamespace(get_active=lambda: False)
    form = SimpleNamespace(
        security_row=selected,
        band_row=selected,
        firewall_row=selected,
        hidden_row=switch,
        isolation_row=switch,
        ipv6_row=switch,
        max_clients_row=SimpleNamespace(get_value=lambda: 0),
        channel_row=SimpleNamespace(get_value=lambda: channel),
        ssid_row=text,
        password_row=text,
        country_row=text,
        ap_row=text,
        uplink_row=text,
        subnet_row=text,
        dns_row=text,
    )
    assert HotspotWindow._collect_overrides(form)["channel"] == channel
