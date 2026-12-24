# iOS 12 / Samsung Galaxy A2 Core (SM-A260G) — Research Workspace

> **Status: research only. Not a bootable ROM.** This repository organizes investigation and handoff work for a proposed iOS 12/XNU compatibility experiment on the Samsung Galaxy A2 Core.

## Target

- Device: Samsung Galaxy A2 Core, model **SM-A260G**
- SoC: Samsung Exynos 7870 (verify against the exact device/board revision)
- Memory target: 1 GB physical RAM
- Desired outcome: genuine iOS 12 userspace and interface, working display and touchscreen
- Build host: GitHub Actions
- Device-side Termux/PC: not required for the hosted research/build workflow

## Reality check

The iPhone 6 running iOS 12 with 1 GB RAM is evidence that Apple's iOS 12 software was designed to run within that memory class on Apple's own A8 platform. It is **not** evidence that the same iOS build can boot on Exynos 7870.

A real port would require, at minimum:

1. A boot chain capable of loading a compatible kernel and device tree.
2. An XNU kernel adapted to the Exynos 7870 platform and Samsung boot environment.
3. Working low-level memory, interrupt, timer, CPU, and storage support.
4. A display path and touchscreen driver integrated with the target kernel/platform.
5. Compatible iOS 12 userspace binaries, frameworks, services, graphics stack, and launch environment.
6. A lawful and technically valid way to obtain and use the required Apple software components.

The public XNU source is not the complete iOS operating system. Many iOS frameworks, drivers, services, firmware components, and build inputs are proprietary. GitHub Actions cannot create those missing components automatically.

## Memory policy

Initial research target: **1 GB physical RAM, no mandatory ZRAM or swap**.

Do not assume that ZRAM or swap is required just because the device has 1 GB RAM. First establish whether the kernel and userspace can boot and measure memory use. ZRAM is an optional later experiment; swap is not a substitute for physical RAM and may cause severe performance and storage-wear concerns.

## Repository map

- `docs/hardware.md` — device and board facts to verify
- `docs/boot-architecture.md` — boot-chain investigation checklist
- `docs/xnu-compatibility.md` — XNU porting questions
- `docs/ios12-userspace.md` — userspace and GUI dependencies
- `docs/memory.md` — 1 GB RAM strategy
- `docs/developer-handoff.md` — concise handoff checklist
- `sources/SOURCES.md` — upstream sources and research links
- `.github/workflows/research.yml` — safe documentation validation workflow

## Safety

Do not flash experimental images, modify boot partitions, or wipe the existing ROM as part of this research stage. Keep the current working recovery/ROM intact and make verified backups before any later device experiments.
