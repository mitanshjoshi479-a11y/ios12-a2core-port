# Hardware research — SM-A260G

## Known target (verify on the physical handset)

| Item | Current working assumption | Verification needed |
|---|---|---|
| Model | Samsung Galaxy A2 Core SM-A260G | Confirm model label and firmware product string |
| SoC | Exynos 7870 family | Confirm exact board/SoC revision from reliable device data |
| CPU | ARM Cortex-A53 family | Confirm supported execution state and kernel configuration |
| RAM | 1 GB | Confirm usable RAM reported by booted system |
| Display | 540 × 960 class commonly listed for A2 Core | Confirm panel and display controller |
| Touch | Capacitive touchscreen | Identify exact touch controller, bus, firmware, IRQ and reset GPIO |
| Existing software | User reports LineageOS 18.1/TWRP | Record exact build and recovery versions |

## Required hardware inventory

The developer should collect, from a known-good Android/Linux boot and matching SM-A260G firmware:

- Exact board/platform identifier and SoC revision.
- Bootloader version and boot image format.
- Kernel version, config, command line, DTB/DTBO and partition map.
- Display panel/controller, bridge (if any), framebuffer/display pipeline and clocks.
- Touch controller model, I2C/SPI address, interrupt line, reset line and firmware requirements.
- DRAM layout/reserved regions, interrupt controller, timers, clocks, regulators and power domains.
- Storage controller and partition layout.
- Device-specific firmware blobs and their licensing/redistribution status.

Do not infer SM-A260G details from SM-A260F or another regional variant without checking the board and firmware differences.
