# iOS 12 userspace and graphical interface

## Desired visible result

- iOS 12 lock screen
- iOS 12 SpringBoard home screen
- Touch input and gesture handling
- App launching and navigation

## Dependencies beyond XNU

A genuine iOS graphical environment relies on a large set of Apple frameworks and services, including (but not limited to) UIKit, CoreFoundation, graphics/compositing services, launch services, security/trust services, daemons, and device-specific components.

The exact dependency graph must be determined for the selected iOS 12 build. Public XNU source alone does not provide these components.

## Required research

- Exact iOS 12 build and supported hardware/SoC family.
- ARM64 userspace ABI and dynamic linker expectations.
- Framework and daemon dependency graph.
- Code-signing, trust cache and entitlement requirements.
- Graphics/compositor and display integration.
- Touch event path into the UIKit event system.
- App installation, launch and sandbox dependencies.
- Required firmware and proprietary components.

## Milestone definition

A static image that resembles SpringBoard, or a launcher running on Android, is not a genuine iOS port. The handoff must clearly label any prototype or mock interface and must not describe it as real iOS.
