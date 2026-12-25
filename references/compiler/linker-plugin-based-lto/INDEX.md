# Linker-plugin-based LTO

- Open when starting with `-C linker-plugin-lto`, using LLD, or passing the path of `LLVMgold.so` for another linker. [Linker-plugin-based LTO: enabling it and specifying the linker plugin](enabling-it-and-choosing-the-plugin.md).
- Open when a C or C++ program links a Rust static library and Clang drives the final link with `-flto`. [Rust `staticlib` as dependency in C/C++ program](rust-staticlib-as-dependency-in-c-cpp-program.md).
- Open when `rustc` or Cargo drives the link and the C objects were built by `clang` with `-flto=thin`. [C/C++ code as a dependency in Rust](c-cpp-code-as-a-dependency-in-rust.md).
- Open when code built with `flang` should be optimized together with a Rust program. [Fortran code as a dependency in Rust](fortran-code-as-a-dependency-in-rust.md).
- Open when cross-language optimization is needed on Windows through `lld-link` and Cargo's `cc` crate. [Usage with clang-cl and `x86_64-pc-windows-msvc`](clang-cl-and-x86-64-pc-windows-msvc.md).
- Open when the linker plugin cannot read the bitcode, or when choosing the Clang release for a Rust release. [Toolchain Compatibility: matching Clang and `rustc` LLVM versions](toolchain-compatibility.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
