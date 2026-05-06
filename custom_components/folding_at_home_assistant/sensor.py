"""Sensor platform for Folding at Home Assistant."""

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .data import FoldingAtHomeAssistantConfigEntry


async def async_setup_entry(
    hass: HomeAssistant,
    entry: FoldingAtHomeAssistantConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform."""
    async_add_entities([FoldingAtHomeCpuSensor(entry)])


class FoldingAtHomeCpuSensor(SensorEntity):
    """Representation of a Folding at Home CPU sensor."""

    _attr_has_entity_name = True
    _attr_name = "Number of CPUs"
    _attr_native_value = 2

    def __init__(self, entry: FoldingAtHomeAssistantConfigEntry) -> None:
        """Initialize the sensor."""
        self._attr_unique_id = f"{entry.entry_id}_cpus"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
        )