# Boot architecture investigation

## Questions to resolve before writing a bootloader

1. Which bootloader stages are present on the exact SM-A260G firmware?
2. What image format and header does the bootloader accept?
3. Is the bootloader locked or unlockable on this variant, and what data-loss/security implications apply?
4. Which DTB/DTBO is loaded, and how is it selected?
5. What kernel entry convention, CPU state, exception level, memory map and reserved-memory layout are supplied?
6. What trust/signature checks are enforced?
7. Can a research image be tested without overwriting the known-good recovery or system?

## Minimum platform bring-up sequence

A developer should treat these as separate milestones:

- Document bootloader-to-kernel handoff.
- Establish early serial/logging or another reliable diagnostic channel.
- Establish exception vectors, CPU topology, timer and interrupt controller.
- Establish physical memory map and allocator.
- Establish storage access and a controlled root filesystem.
- Establish display output.
- Establish touchscreen input and event delivery.
- Only then investigate the iOS userspace launch path.

A successful kernel entry is not equivalent to a working iOS boot.
