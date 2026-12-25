"""The shared hot_reload.py is wired in: the action exists and reloads the entry."""

from __future__ import annotations

from custom_components.seerr.const import DOMAIN
from homeassistant.config_entries import ConfigEntryState


async def test_reload_code_reloads_the_entry(hass, loaded) -> None:
    assert hass.services.has_service(DOMAIN, "reload_code")

    await hass.services.async_call(DOMAIN, "reload_code", {}, blocking=True)
    await hass.async_block_till_done()

    assert loaded.state is ConfigEntryState.LOADED
    assert hass.services.has_service(DOMAIN, "search")
