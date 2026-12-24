# Source review checklist — SM-A260G

- [ ] Verify that upstream `a2corelte` source matches the user's exact SM-A260G board and firmware.
- [ ] Record Samsung firmware build and bootloader version.
- [ ] Identify boot image format, DTB/DTBO placement and kernel command line.
- [ ] Locate exact Exynos 7870 CPU, interrupt, timer, memory, clock and regulator support.
- [ ] Confirm display panel/controller and determine whether early framebuffer handoff survives the boot chain.
- [ ] Confirm touchscreen is Synaptics RMI4 over I²C on the exact handset.
- [ ] Confirm I²C bus/address, interrupt GPIO/polarity, reset, regulator and firmware requirements.
- [ ] Identify storage controller and exact partition layout.
- [ ] Identify XNU release relevant to iOS 12 and assess missing Apple platform code.
- [ ] Map iOS 12 userspace, graphics, signing and framework dependencies.
- [ ] Document proprietary components and licensing constraints.

## Known upstream clues

See `a2corelte-upstream-findings.md` for the 2025 Linux device-tree patch details: framebuffer node, Synaptics RMI4 touchscreen node, I²C bus/address, IRQ, supply and coordinate limits.

## Evidence rule

A Linux device-tree property is not proof of a working XNU driver. Mark a component as supported only after its exact hardware and target-kernel implementation have been demonstrated.
