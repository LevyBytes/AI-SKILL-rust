# `hexagon-unknown-qurt`: maintainers, requirements and linking

## `hexagon-unknown-qurt`

**Tier: 3**

Rust for Hexagon QuRT (Qualcomm Real-Time OS).

| Target               | Description |
| -------------------- | ------------|
| hexagon-unknown-qurt | Hexagon 32-bit QuRT |

## Target maintainers

[@androm3da](https://github.com/androm3da)

## Requirements

This target is cross-compiled. There is support for `std`. The target uses
QuRT's standard library and runtime.

By default, code generated with this target should run on Hexagon DSP hardware
running the QuRT real-time operating system.

- `-Ctarget-cpu=hexagonv69` targets Hexagon V69 architecture (default)
- `-Ctarget-cpu=hexagonv73` adds support for instructions defined up to Hexagon V73

Functions marked `extern "C"` use the [Hexagon architecture calling convention](https://lists.llvm.org/pipermail/llvm-dev/attachments/20190916/21516a52/attachment-0001.pdf).

This target generates position-independent ELF binaries by default, making it
suitable for both static images and dynamic shared objects.

The [Hexagon SDK](https://softwarecenter.qualcomm.com/catalog/item/Hexagon_SDK) is
required for building programs for this target.

## Linking

This target uses `hexagon-clang` from the Hexagon SDK as the default linker.
The linker is available at paths like
`/opt/Hexagon_SDK/6.4.0.2/tools/HEXAGON_Tools/19.0.04/Tools/bin/hexagon-clang`.

Alternative linkers include:

- [eld](https://github.com/qualcomm/eld), which is provided with both
  [the opensource hexagon toolchain](https://github.com/quic/toolchain_for_hexagon)
  and the Hexagon SDK
- `rust-lld` can be used by specifying `-C linker=rust-lld`

Source: [`hexagon-unknown-qurt`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-qurt.html).
