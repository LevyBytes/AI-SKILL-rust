# `bpf*-unknown-none`: maintainers and requirements

## `bpf*-unknown-none`

**Tier: 3**

* `bpfeb-unknown-none` (big endian)
* `bpfel-unknown-none` (little endian)

Targets for the 64-bit [BPF virtual machine](https://ebpf.io/).

## Target maintainers

[@nagisa](https://github.com/nagisa) [@vadorovsky](https://github.com/vadorovsky)

## Requirements

BPF targets require a Rust toolchain with the `rust-src` component. In
addition, you must install the [bpf-linker](https://github.com/aya-rs/bpf-linker).

They don't support std and alloc and are meant for a `no_std` environment.

`extern "C"` uses the [BPF ABI calling convention](https://www.kernel.org/doc/html/v6.13/bpf/standardization/abi.html).

Produced binaries use the ELF format.

BPF virtual machines provide a [JIT compiler](https://www.kernel.org/doc/html/v6.13/networking/filter.html#jit-compiler) that compiles the BPF
bytecode into the native host architecture.

Running BPF programs on most host architectures requires Linux kernel 4.18,
[that introduced BTF](https://github.com/torvalds/linux/commit/69b693f0a), or newer. On RISC-V hosts that
requirement goes up to [5.7](https://github.com/torvalds/linux/commit/5f316b65e), on PowerPC32 - to [5.13]
[linux-commit-ppc32](https://github.com/torvalds/linux/commit/51c66ad84), and on LoongArch - to [6.1](https://github.com/torvalds/linux/commit/5dc615520).

Source: [`bpf-unknown-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/bpf-unknown-none.html).
