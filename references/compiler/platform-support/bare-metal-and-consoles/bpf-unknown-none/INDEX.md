# `bpf*-unknown-none`

- Open when installing `bpf-linker` and `rust-src`, or checking the Linux kernel version that BPF programs need. [`bpf*-unknown-none`: maintainers and requirements](maintainers-and-requirements.md).
- Open when setting the target in Cargo's configuration, or writing the `#[panic_handler]` a BPF program needs. [`bpf*-unknown-none`: building the target, Rust programs and the panic handler](building.md).
- Open when unit tests of a BPF crate must run on the build machine. [`bpf*-unknown-none`: testing on the host](testing.md).
- Open when the host's endianness or architecture affects a probe, or when linking bitcode that `clang` made from C. [`bpf*-unknown-none`: cross-compilation toolchains and C code](c-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
