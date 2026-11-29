"""Constants for the pima_force integration."""

import logging
from typing import Final

DOMAIN: Final = "pima_force"
TITLE: Final = "Pima Force"
LOGGER = logging.getLogger(__package__)

DEFAULT_LISTENING_PORT: Final = 10001
CONF_ZONES: Final = "zones"
SERVICE_GET_ZONES: Final = "get_zones"
SERVICE_SET_ZONES: Final = "set_zones"
SERVICE_SET_OPEN: Final = "set_open"
SERVICE_SET_CLOSED: Final = "set_closed"

DEVICE_MANUFACTURER: Final = "Pima"
DEVICE_MODEL: Final = "Force"

ATTR_LAST_OPEN: Final = "last_open"
ATTR_LAST_CLOSE: Final = "last_close"
ATTR_LAST_SET: Final = "last_set"
ATTR_ZONE: Final = "zone"

SIA_PIMA_KEEP_CONNECTED_QUALIFIER: Final = "KC"
ADM_CID_PIMA_ZONE_STATUS_CODE: Final = "760"
ADM_CID_EVENT_QUALIFIER_OPEN: Final = "1"
ADM_CID_EVENT_QUALIFIER_CLOSE: Final = "3"

# --- icepro fork: system events from the same SIA/ADM-CID feed ---------------
# Contact ID codes the panel sends besides 760 (zone status). Qualifier "1" is a
# new event / opening (disarm), "3" is a restore / closing (arm).
ADM_CID_PIMA_OUTPUT_STATUS_CODE: Final = "770"
ADM_CID_AWAY_ARM_CODES: Final = frozenset(
    {"400", "401", "402", "403", "404", "405", "407", "408", "409"}
)
ADM_CID_HOME_ARM_CODES: Final = frozenset({"441", "442"})
ADM_CID_PARTIAL_ARM_CODE: Final = "456"
ADM_CID_CANCEL_CODE: Final = "406"
# Pima sends 138 ("near alarm") when an entry/exit-delay zone opens while armed:
# the entry delay has started. A real alarm follows as 13x when it expires.
ADM_CID_ENTRY_DELAY_CODE: Final = "138"
ADM_CID_ALARM_CODE_MIN: Final = 100
ADM_CID_ALARM_CODE_MAX: Final = 146
# Fallback if neither a disarm nor an alarm follows an entry delay.
ENTRY_DELAY_TIMEOUT_SECONDS: Final = 120

ATTR_ARMED_MODE: Final = "armed_mode"
ATTR_USER: Final = "user"
ATTR_PARTITION: Final = "partition"
ATTR_TRIGGER_ZONE: Final = "trigger_zone"
ATTR_TRIGGER_CODE: Final = "trigger_code"
ATTR_LAST_EVENT_CODE: Final = "code"
ATTR_LAST_EVENT_QUALIFIER: Final = "qualifier"
ATTR_LAST_EVENT_RI: Final = "ri"
ATTR_LAST_EVENT_TIME: Final = "time"
ATTR_OUTPUTS: Final = "outputs"

# Troubles: Contact ID 3xx (system/peripheral/communication/sensor troubles) and
# tamper codes. Qualifier "1" starts a trouble, "3" restores it. Codes that the
# panel reports as one-off events (no restore ever follows) are not tracked.
ADM_CID_TROUBLE_CODE_MIN: Final = 300
ADM_CID_TROUBLE_CODE_MAX: Final = 399
ADM_CID_TAMPER_CODES: Final = frozenset({"137", "144", "145"})
ADM_CID_EVENT_ONLY_CODES: Final = frozenset({"305", "306", "313", "354"})
ADM_CID_TROUBLE_NAMES: Final[dict[str, str]] = {
    "137": "Tamper",
    "144": "Sensor tamper",
    "145": "Expansion module tamper",
    "300": "System trouble",
    "301": "AC power loss",
    "302": "Low system battery",
    "303": "RAM checksum bad",
    "304": "ROM checksum bad",
    "307": "Self-test failure",
    "308": "System shutdown",
    "309": "Battery test failure",
    "310": "Ground fault",
    "311": "Battery missing",
    "312": "Power supply overcurrent",
    "320": "Sounder/relay trouble",
    "321": "Bell 1 trouble",
    "322": "Bell 2 trouble",
    "330": "System peripheral trouble",
    "333": "Expansion module failure",
    "337": "Expansion module DC loss",
    "338": "Expansion module low battery",
    "344": "RF jamming",
    "350": "Communication trouble",
    "351": "Telco 1 fault",
    "352": "Telco 2 fault",
    "355": "Loss of radio supervision",
    "373": "Fire loop trouble",
    "380": "Sensor trouble",
    "381": "Loss of RF supervision",
    "383": "Sensor tamper",
    "384": "RF low battery",
}
# Zone bypass: 570-574, qualifier "1" bypassed, "3" bypass removed.
ADM_CID_BYPASS_CODES: Final = frozenset({"570", "571", "572", "573", "574"})
ADM_CID_PERIODIC_TEST_CODES: Final = frozenset({"602", "603"})

ATTR_TROUBLES: Final = "troubles"
ATTR_TROUBLE_CODE: Final = "code"
ATTR_TROUBLE_NAME: Final = "name"
ATTR_TROUBLE_RI: Final = "ri"
ATTR_TROUBLE_SINCE: Final = "since"
ATTR_BYPASSED_ZONES: Final = "bypassed_zones"
ATTR_LAST_TEST_REPORT: Final = "last_test_report"
