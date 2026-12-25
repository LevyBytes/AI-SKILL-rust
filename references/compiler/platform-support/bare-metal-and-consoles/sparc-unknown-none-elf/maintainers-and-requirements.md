# `sparc-unknown-none-elf`: maintainers and requirements

## `sparc-unknown-none-elf`

**Tier: 3**

Rust for bare-metal 32-bit SPARC V7 and V8 systems, e.g. the Gaisler LEON3.

| Target                 | Descriptions                              |
| ---------------------- | ----------------------------------------- |
| sparc-unknown-none-elf | SPARC V7 32-bit (freestanding, hardfloat) |

## Target maintainers

[@jonathanpallant](https://github.com/jonathanpallant)

## Requirements

[Cross-compiled target without `std`; `alloc` needs an allocator of your own](../../linux/mips64-openwrt-linux-musl.md#requirements).

By default, code generated with this target should run on any `SPARC` hardware;
enabling additional target features may raise this baseline.

- `-Ctarget-cpu=v8` adds the extra SPARC V8 instructions.

- `-Ctarget-cpu=leon3` adds the SPARC V8 instructions and sets up scheduling to
  suit the Gaisler Leon3.

Functions marked `extern "C"` use the [standard SPARC architecture calling
convention](https://sparc.org/technical-documents/).

This target generates ELF binaries. Any alternate formats or special
considerations for binary layout will require linker options or linker scripts.

Source: [`sparc-unknown-none-elf`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/sparc-unknown-none-elf.html).
