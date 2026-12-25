# `aarch64-unknown-linux-pauthtest`

- Open when asking what the target signs, which hardware it needs and whether `std` works. [`aarch64-unknown-linux-pauthtest`: maintainers, requirements and standard library support](maintainers-and-requirements.md).
- Open when preparing the musl sysroot and Clang wrapper that support pointer authentication. [`aarch64-unknown-linux-pauthtest`: Building the toolchain](building-the-toolchain.md).
- Open when patching `cc-rs`, `libc` and `backtrace` and naming the Clang wrapper as compiler and linker of a `rustc` build. [`aarch64-unknown-linux-pauthtest`: Building the target](building-the-target.md).
- Open when compiling a small project whose Rust code calls C through signed function pointers. [`aarch64-unknown-linux-pauthtest`: Building Rust programs, and the Rust side of the pointer authentication example](building-rust-programs-that-call-c.md).
- Open when compiling the C half of a mixed program so that both languages agree on signed pointers. [`aarch64-unknown-linux-pauthtest`: C side of the example, running it, and cross-compilation toolchains](c-code.md).
- Open when turning one PAC feature on or off with `-Zpointer-authentication`. [`aarch64-unknown-linux-pauthtest`: Controlling pointer authentication features](pointer-authentication-option.md).
- Open when running the assembly, codegen and run-make tests for pointer authentication with `x.py`. [`aarch64-unknown-linux-pauthtest`: Testing](testing.md).
- Open when direct calls carry signing data they do not need, or when checking the known gaps of the implementation. [`aarch64-unknown-linux-pauthtest`: Limitations](limitations.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
