# Upstream Linux findings for Samsung Galaxy A2 Core (a2corelte)

**Research status:** Public upstream Linux device-tree patch reviewed. This is useful hardware evidence, but it is not an XNU driver and does not by itself prove every SM-A260G production board has identical components.

## Primary source

- Linux kernel mailing-list patch, 13 April 2025: [Initial device-tree support for Samsung Galaxy A2 Core](https://lkml.iu.edu/2504.1/08911.html)
- Related upstream Linux commit: [Exynos7870 A2 Core device-tree support](https://gbmc.googlesource.com/linux/%2B/d5cbf26a5c8f57536fcbce4edd4597af2eeb4273)

The patch identifies the device as `samsung,a2corelte`, compatible with `samsung,exynos7870`, and adds `exynos7870-a2corelte.dts`.

## Findings directly visible in the device-tree patch

### Display

- A `simple-framebuffer` node is described at physical address `0x67000000`.
- Framebuffer dimensions are `540 × 960`.
- Pixel format is `a8r8g8b8`.

This is evidence of a framebuffer handoff description. It does **not** establish that the complete display controller, panel initialization, backlight, acceleration or iOS graphics stack is supported.

### Touchscreen

The device tree describes:

- I²C controller: `i2c6`
- Touchscreen node: `touchscreen@4b`
- Compatible string: `syna,rmi4-i2c`
- I²C address: `0x4b`
- Interrupt parent/pin: `gpa0`, pin 6
- Interrupt trigger: level-low
- Pinctrl group: `touch_irq`
- Supply: `vdd_ldo35`, specified at 2.8 V
- Synaptics reset delay: 200 ms
- Synaptics startup delay: 200 ms
- RMI function nodes: F01 and F12
- Clip limits: X high 539, Y high 959

This strongly suggests a Synaptics RMI4-over-I²C touchscreen configuration in the upstream `a2corelte` device tree. Confirm it against the exact SM-A260G firmware/device before treating it as definitive for the user's handset.

### Memory

The patch's memory node begins at `0x40000000` and declares a size of `0x3f200000`. This is a device-tree memory description, not a guarantee of the RAM amount available to iOS. Reserved regions and board variants must be accounted for.

### Serial/debug

The device tree selects `serial2` as `stdout-path`, which may be useful for Linux early-console research if the relevant UART is physically accessible and correctly configured. Do not assume a usable external serial connector exists.

## What this means for the proposed XNU port

The touchscreen hardware is no longer completely unidentified: there is a concrete upstream Linux description to investigate. However, a Linux `syna,rmi4-i2c` driver cannot simply be loaded into XNU. A developer would need to implement or adapt an XNU-compatible I²C controller path, GPIO/interrupt handling, power/reset sequencing, RMI4 protocol handling and input-event integration.

Likewise, a `simple-framebuffer` handoff may help show early pixels only if the Samsung boot chain leaves that buffer intact and the kernel can map it. It is not a complete display driver or a working iOS compositor.

## Exact-device verification still required

- Compare the SM-A260G stock device tree / kernel source against `exynos7870-a2corelte.dts`.
- Confirm touchscreen controller identification from the running Linux input device and matching driver logs.
- Confirm I²C bus/address, IRQ and regulator values against the exact firmware.
- Confirm display panel and controller identity; this patch's simple framebuffer node does not name the panel.
- Record the exact source commit and any local changes used.
