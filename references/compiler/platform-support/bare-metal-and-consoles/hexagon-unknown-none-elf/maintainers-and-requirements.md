# `hexagon-unknown-none-elf`: maintainers, requirements and linking

## `hexagon-unknown-none-elf`

**Tier: 3**

Rust for baremetal Hexagon DSPs.

| Target                   | Descriptions                              |
| ------------------------ | ----------------------------------------- |
| hexagon-unknown-none-elf | Hexagon 32-bit (freestanding, hardfloat)  |

## Target maintainers

[@androm3da](https://github.com/androm3da)

## Requirements

[Cross-compiled target without `std`; `alloc` needs an allocator of your own](../../linux/mips64-openwrt-linux-musl.md#requirements).

By default, code generated with this target should run on Hexagon DSP hardware.

- `-Ctarget-cpu=hexagonv73` adds support for instructions defined up to Hexagon V73.

Functions marked `extern "C"` use the [Hexagon architecture calling convention](https://lists.llvm.org/pipermail/llvm-dev/attachments/20190916/21516a52/attachment-0001.pdf).

This target generates PIC ELF binaries.

## Linking

This target selects `rust-lld` by default.  Another option to use is
[eld](https://github.com/qualcomm/eld), which is also provided with
[the opensource hexagon toolchain](https://github.com/quic/toolchain_for_hexagon)
and the Hexagon SDK.

Source: [`hexagon-unknown-none-elf`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-none-elf.html).
