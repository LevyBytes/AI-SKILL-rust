# 32-bit Arm Linux

- Open when finding out which 32-bit Arm Linux targets exist and what the parts of a target name stand for. [Arm Linux support in Rust: the targets and their names](target-names.md).
- Open when choosing between `arm`, `armv4t`, `armv5te`, `armv7` and `thumbv7neon` for a processor such as the one in a Raspberry Pi Zero. [Architecture Component of an Arm Linux target name](architecture-component.md).
- Open when choosing between `gnueabi`, `gnueabihf`, `musleabi`, `musleabihf` and `uclibceabi`, or soft and hard floating point. [ABI Component of an Arm Linux target name](abi-component.md).
- Open when choosing a cross `gcc` as linker in `.cargo/config.toml`, and matching its architecture flags and C library to the board. [Cross Compilation for Arm Linux](cross-compilation.md).
- Open when building Linux programs for big-endian Arm in the BE8 format. [`armeb-unknown-linux-gnueabi`](armeb-unknown-linux-gnueabi.md).
- Open when building for Linux on ARMv5TE processors without a floating-point unit. [`armv5te-unknown-linux-gnueabi`](armv5te-unknown-linux-gnueabi.md).
- Open when building for 32-bit Armv7-A Linux 3.2 or later with glibc, soft-float or hard-float. [`armv7-unknown-linux-gnueabi` and `armv7-unknown-linux-gnueabihf`](armv7-unknown-linux-gnueabi-and-gnueabihf.md).
- Open when building a toolchain for softfloat Armv7-A routers that use uClibc-ng. [`armv7-unknown-linux-uclibceabi`: maintainers, requirements and building the target](armv7-unknown-linux-uclibceabi-maintainers-and-requirements.md).
- Open when compiling on the device or from a PC with Tomatoware, or testing in QEMU or a chroot. [`armv7-unknown-linux-uclibceabi`: Building Rust programs](armv7-unknown-linux-uclibceabi-building-rust-programs.md).
- Open when building for hard-float Armv7-A Linux devices that use uClibc-ng. [`armv7-unknown-linux-uclibceabihf`](armv7-unknown-linux-uclibceabihf.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
