# Developer handoff — SM-A260G / iOS 12 feasibility

## Requested outcome

Investigate whether genuine iOS 12 can be ported to Samsung Galaxy A2 Core SM-A260G (Exynos 7870), with a working display, touchscreen, lock screen, SpringBoard home screen, app launching and navigation.

## Explicit constraints

- Initial RAM target: 1 GB physical RAM.
- Do not make ZRAM or swap mandatory before measurements.
- Build/research host: GitHub Actions where practical.
- No Termux required on the phone for hosted builds.
- Keep current working ROM and recovery untouched during research.

## Please provide an honest feasibility report

For each item, mark **available / needs porting / proprietary or unavailable / unknown**:

1. Bootloader handoff and image format.
2. XNU source/version and ARM64 platform support.
3. Exynos 7870 CPU, interrupt, timer and memory support.
4. Storage and root filesystem support.
5. Display controller/panel support.
6. Touch controller and event path.
7. iOS 12 userspace/framework availability and ABI compatibility.
8. Graphics compositor and SpringBoard startup.
9. Code-signing, trust and entitlement requirements.
10. Expected memory use on 1 GB.

## Required deliverables from developer

- Exact hardware inventory with evidence.
- Source/version matrix and license notes.
- Architecture diagram.
- Build reproducibility notes.
- Risk register and milestone estimates.
- A clear distinction between a kernel boot, a userspace shell, a GUI prototype and a genuine iOS 12 boot.

## Stop conditions

Do not flash or erase partitions until there is a verified recovery path, matching device image, full backup and a reviewed test plan. Do not claim success based on an Android launcher or static mockup.
