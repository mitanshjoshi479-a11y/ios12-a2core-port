# XNU compatibility research

## Scope

Apple publishes portions of XNU, but a public XNU source checkout is not a complete, ready-to-build iOS 12 kernel package for arbitrary ARM64 hardware.

## Platform work to investigate

- ARM64 CPU bring-up and exception-level assumptions.
- Interrupt controller implementation and interrupt routing.
- Generic and platform timers.
- Physical memory map, page tables, cache coherency and DMA constraints.
- Device tree/platform description expectations.
- Storage and root-filesystem access.
- Display and touchscreen driver architecture.
- Kernel configuration, private interfaces, symbols and version matching.
- Required proprietary firmware and platform components.

## Compatibility questions

1. Which XNU release/tag corresponds to the intended iOS 12 release?
2. Does that source include the required ARM64 platform code, or is essential code proprietary?
3. What Apple-specific boot arguments, device tree properties and trust mechanisms are expected?
4. Can the Exynos 7870 platform be represented without Apple-specific SoC services?
5. Which kernel extensions/drivers are required for display and touch?
6. What is the lawful source and compatibility status of every non-open component?

## Important boundary

Do not assume a generic ARM64 XNU build will boot on Exynos. The kernel needs platform-specific support, and iOS userspace has dependencies beyond the kernel.
