# `*-unknown-uefi`

- Open when checking the calling convention, PE32+ format, stack and floating-point rules of UEFI code. [`*-unknown-uefi`: maintainers and requirements](maintainers-and-requirements.md).
- Open when installing a UEFI target with `rustup`, or booting the result in QEMU with `uefi-run`. [`*-unknown-uefi`: building and testing](building-and-testing.md).
- Open when mixing firmware code from EDK2, gnu-efi or Clang with Rust. [`*-unknown-uefi`: cross-compilation toolchains and C code](c-code.md).
- Open when choosing between the `efi`, `r-efi` and `uefi-rs` libraries. [`*-unknown-uefi`: Ecosystem of crates](ecosystem-crates.md).
- Open when a minimal `no_std` UEFI program with an entry point and panic handler is needed. [`*-unknown-uefi`: Example: Freestanding, and Hello World with `r-efi`](examples-without-std.md).
- Open when building `std` for UEFI, or checking which of its modules work and how. [`*-unknown-uefi`: Rust std for UEFI](std-support.md).
- Open when a UEFI program should use `println!`, `OsString` and `Vec`. [`*-unknown-uefi`: Example: Hello World With std](example-with-std.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
