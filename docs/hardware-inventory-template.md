# Samsung Galaxy A2 Core SM-A260G — hardware inventory

**Status:** partial upstream evidence; exact SM-A260G production-board match remains to be verified.

## Device identity

| Field | Current information | Status |
|---|---|---|
| Model | Samsung Galaxy A2 Core SM-A260G | User-confirmed model |
| Device codename in upstream Linux patch | `a2corelte` | Upstream device-tree evidence |
| SoC | Exynos 7870 | Upstream device-tree compatible string |
| CPU | ARMv8-capable Cortex-A53 family | Verify exact runtime/platform configuration |
| RAM | 1 GB user-reported configuration | Measure usable memory and reserved regions |
| Display mode | 540 × 960 framebuffer described | Upstream device-tree evidence; panel not identified |
| Touch | Synaptics RMI4 I²C described | Upstream device-tree evidence; verify exact handset |

## Boot and board

| Item | Value | Status |
|---|---|---|
| Bootloader stages | UNKNOWN | Exact Samsung firmware research required |
| Boot image format/header | UNKNOWN | Inspect matching stock boot image |
| Unlock state | UNKNOWN | Verify exact model and firmware |
| DTB/DTBO arrangement | UNKNOWN | Inspect matching boot image |
| Linux kernel version/config | UNKNOWN for exact installed build | Record exact stock/custom kernel |
| Memory node | Base `0x40000000`, size `0x3f200000` in upstream DTS | Upstream patch; verify variant |
| UART stdout | `serial2` in upstream DTS | Physical access/configuration unknown |

## Display

| Item | Value | Status |
|---|---|---|
| Framebuffer address | `0x67000000` | Upstream DTS |
| Framebuffer dimensions | 540 × 960 | Upstream DTS |
| Framebuffer format | `a8r8g8b8` | Upstream DTS |
| Physical panel vendor/model | UNKNOWN | Must identify separately |
| Display controller / panel initialization | UNKNOWN | Must identify separately |
| Backlight path | UNKNOWN | Must identify separately |
| GPU | Mali family associated with Exynos 7870; exact configuration needs source verification | Not enough to claim iOS graphics support |

## Touchscreen

| Item | Value | Status |
|---|---|---|
| Controller family | Synaptics RMI4 | Upstream DTS compatible string `syna,rmi4-i2c` |
| Bus | I²C controller `i2c6` | Upstream DTS |
| I²C address | `0x4b` | Upstream DTS |
| Interrupt | `gpa0` pin 6, level-low | Upstream DTS |
| Power supply | `vdd_ldo35`, 2.8 V | Upstream DTS |
| Reset/startup delay | 200 ms / 200 ms | Upstream DTS |
| RMI functions | F01 and F12 | Upstream DTS |
| Coordinate clip limits | X 0–539, Y 0–959 | Upstream DTS |
| Exact SM-A260G confirmation | Pending | Compare exact firmware/source/device logs |

## Storage and power

| Item | Value | Status |
|---|---|---|
| Storage controller | eMMC described via `mmc0` in upstream DTS | Verify exact board |
| Partition map | UNKNOWN | Matching firmware metadata required |
| Regulators/clocks/power domains | Partial regulator and clock descriptions in upstream DTS | Full review required |

## Evidence standard

Record the exact source URL, commit/tag, file path, property/driver name, variant match and confidence for every item. Do not treat generic `a2corelte` evidence as final proof for SM-A260G until the exact regional firmware is compared.

## Porting implication

Linux device-tree values are useful hardware documentation, not ready-made XNU drivers. Display and touch still need platform-specific XNU integration.
