"""Diagnostics support for Pima Force."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant

    from . import PimaForceConfigEntry


async def async_get_config_entry_diagnostics(
    _: HomeAssistant, entry: PimaForceConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    data: dict[str, Any] = {"state": entry.state.value, "options": dict(entry.options)}
    if (runtime_data := getattr(entry, "runtime_data", None)) is not None:
        data["listening"] = runtime_data.coordinator.listening
        data["last_message"] = (
            last.isoformat()
            if (last := runtime_data.coordinator.last_message)
            else None
        )
        data["zone_states"] = runtime_data.coordinator.zones
        system = runtime_data.coordinator.system
        data["system"] = {
            "state": system.state,
            "armed_mode": system.armed_mode,
            "last_event": system.last_event_text,
            "outputs": system.outputs,
            "troubles": list(system.troubles.values()),
            "bypassed_zones": sorted(system.bypassed_zones),
            "last_test_report": system.last_test_report,
        }
    return data
