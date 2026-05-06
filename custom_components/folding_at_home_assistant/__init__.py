"""The Folding at Home Assistant integration."""

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .data import FoldingAtHomeAssistantConfigEntry

_PLATFORMS: list[Platform] = [Platform.SENSOR]

async def async_setup_entry(
    hass: HomeAssistant, entry: FoldingAtHomeAssistantConfigEntry
) -> bool:
    """Set up Folding at Home Assistant from a config entry."""

    await hass.config_entries.async_forward_entry_setups(entry, _PLATFORMS)

    return True


async def async_unload_entry(
    hass: HomeAssistant, entry: FoldingAtHomeAssistantConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, _PLATFORMS)
