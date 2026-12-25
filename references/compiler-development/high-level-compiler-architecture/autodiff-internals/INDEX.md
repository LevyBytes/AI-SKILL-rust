# Autodiff internals

- Open when asking what automatic differentiation offers in Rust, where it is used and what it is built on. [Autodiff internals: `std::autodiff` and Enzyme](how-autodiff-works.md).
- Open when a nightly toolchain should get the `enzyme` component without building the compiler. [Installation of `std::autodiff` with rustup or Nix](installation-with-rustup-or-nix.md).
- Open when configuring a checkout with `--enable-llvm-enzyme` and testing the result. [Build instructions: `rustc` with Enzyme](building-rustc-with-enzyme.md).
- Open when only the LLVM plugin is wanted, built with cmake and without Rust. [Build instruction for Enzyme itself](building-enzyme-itself.md).
- Open when a packaged toolchain must be produced in Docker for the online instance. [Compiler Explorer and dist builds with Enzyme](compiler-explorer-and-dist-builds.md).
- Open when Enzyme fails on a function and prints a large amount of LLVM IR. [Reporting backend crashes: generate, check and minimize an LLVM IR reproducer](llvm-ir-reproducer-of-a-crash.md).
- Open when the extracted module is still thousands of lines long, or an issue for Enzyme should be written. [Reporting backend crashes: minimize further with `llvm-reduce` and report the bug](reducing-further-and-reporting.md).
- Open when printing type analysis or LLVM IR, or switching optimizations off, while debugging differentiated code. [Supported `RUSTFLAGS`: values of `-Z autodiff`](z-autodiff-flags.md).
- Open when asking how Rust memory layouts are described to Enzyme and what it gains from them. [TypeTrees for Autodiff: structure, purpose and an example](what-type-trees-are.md).
- Open when describing the fields of a struct at their byte positions. [TypeTree fields and regular offsets (0, 4, 8, etc.)](type-tree-byte-offsets.md).
- Open when describing an array or slice whose elements all share one type, or a single value behind a reference. [TypeTree offset -1 (special: "everywhere") versus offset 0](type-tree-offset-minus-one.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
