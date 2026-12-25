# `hexagon-unknown-linux-musl`: maintainers, requirements and linking

## `hexagon-unknown-linux-musl`

**Tier: 3**

Target for cross-compiling Linux user-mode applications targeting the Hexagon
DSP architecture.

| Target                   | Descriptions                              |
| ------------------------ | ----------------------------------------- |
| hexagon-unknown-linux-musl | Hexagon 32-bit Linux |

## Target maintainers

[@androm3da](https://github.com/androm3da)
[@quic-mliebel](https://github.com/quic-mliebel)

## Requirements

The target is cross-compiled. This target supports `std`.  By default, code
generated with this target should run on Hexagon DSP hardware.

- `-Ctarget-cpu=hexagonv73` adds support for instructions defined up to Hexagon V73.

[Running binaries with QEMU user emulation, from the package `qemu-user-static`, as follows](m68k-unknown-linux-gnu.md#requirements).

```text
# apt install qemu-user-static
# qemu-hexagon-static ./hello
```

In order to build linux programs with Rust, you will require a linker capable
of targeting hexagon.  You can use `clang`/`lld` from the [hexagon toolchain
using exclusively public open source repos](https://github.com/quic/toolchain_for_hexagon/releases).

Also included in that toolchain is the C library that can be used when creating
dynamically linked executables.

```text
# /opt/clang+llvm-VERSION-cross-hexagon-unknown-linux-musl/x86_64-linux-gnu/bin/qemu-hexagon -L /opt/clang+llvm-VERSION-cross-hexagon-unknown-linux-musl/x86_64-linux-gnu/target/hexagon-unknown-linux-musl/usr/ ./hello
```

## Linking

This target uses `hexagon-unknown-linux-musl-clang` as the default linker.
The linker is available from [the opensource hexagon toolchain](https://github.com/quic/toolchain_for_hexagon/releases)
at paths like `/opt/clang+llvm-21.1.8-cross-hexagon-unknown-linux-musl/x86_64-linux-gnu/bin/hexagon-unknown-linux-musl-clang`.

Alternative linkers include:

- [eld](https://github.com/qualcomm/eld), which is provided with
  the opensource hexagon toolchain and the Hexagon SDK
- `rust-lld` can be used by specifying `-C linker=rust-lld`

Source: [`hexagon-unknown-linux-musl`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-linux-musl.html).
