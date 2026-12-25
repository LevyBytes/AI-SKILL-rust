# Running and debugging on QEMU

- Open when asking which chip the first program is written for and why it can be emulated. [Getting Started: QEMU and the LM3S6965](qemu-target-for-a-first-program.md).
- Open when generating the project with `cargo generate`, Git or a downloaded archive. [Creating a non standard Rust program from `cortex-m-quickstart`](creating-a-non-standard-rust-program.md).
- Open when the first lines of an embedded `main.rs` need explaining. [Program overview: `#![no_std]`, `#![no_main]` and `#[entry]`](program-overview.md).
- Open when setting `target` in `.cargo/config.toml` or choosing the target for a Cortex-M core. [Cross compiling for `thumbv7m-none-eabi`](cross-compiling.md).
- Open when checking the headers and entry point of a compiled Arm program. [Inspecting an ELF binary with `cargo-readobj`](inspecting-an-elf-binary-with-cargo-binutils.md).
- Open when reading the size of each linker section, asking what `.text`, `.data` and `.bss` hold, or viewing the machine code. [Section sizes and disassembly with `cargo-size` and `cargo-objdump`](section-sizes-and-disassembly.md).
- Open when a "Hello, world!" from an emulated chip should be decoded on the host with `qemu-run`. [Running a program on QEMU with `defmt` output through semihosting](running-a-program-on-qemu.md).
- Open when decoding `-cpu cortex-m3 -machine lm3s6965evb`, or setting a runner for `cargo run`. [The QEMU command and its options](the-qemu-command-and-its-options.md).
- Open when the emulator should wait for a debugger with `-gdb tcp::3333 -S`. [Debugging: Starting a remote GDB session with QEMU](starting-a-remote-gdb-session-with-qemu.md).
- Open when following the program from the reset handler to `main` in the emulator. [Setting breakpoints and stepping in GDB](setting-breakpoints-and-stepping-in-gdb.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
