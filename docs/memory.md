# Memory plan — 1 GB target

## Starting configuration

- Physical RAM target: 1 GB.
- ZRAM: not mandatory for the first feasibility assessment.
- Swap: not mandatory for the first feasibility assessment.
- Measure kernel reserved memory, userspace resident memory, graphics buffers and peak boot memory.

## Why the iPhone 6 comparison is limited

The iPhone 6 running iOS 12 had 1 GB RAM, but it used Apple's A8 platform and Apple's tightly integrated drivers, firmware, kernel, graphics stack and userspace. The RAM capacity is a useful reference point, not proof of cross-platform compatibility or equal memory efficiency.

## ZRAM and swap

- ZRAM compresses memory pages in RAM. It can reduce memory pressure but consumes CPU time and some RAM.
- Swap backs memory with storage and is much slower than RAM. It does not solve missing drivers, kernel incompatibility, or unavailable iOS frameworks.
- Do not add either before measuring a working experimental system.
- If later tested, benchmark boot success, memory pressure, responsiveness, storage impact and stability.

## Measurements to request

- Total and usable physical RAM.
- Kernel image and reserved-memory footprint.
- Peak memory during userspace startup.
- Steady-state memory after SpringBoard is running.
- Graphics/display buffer allocation.
- Memory pressure and out-of-memory events.
