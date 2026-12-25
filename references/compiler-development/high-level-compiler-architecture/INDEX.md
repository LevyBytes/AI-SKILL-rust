# High-level compiler architecture

- Open when deciding which later part of the guide to read about a stage of compilation. [High-level compiler architecture: how the following parts are organized](how-the-guide-explains-the-compiler.md).
- Open when locating `rustdoc`, the test suite, the build system, `std`, CI files or books in the `rust-lang/rust` tree. [High-level overview of the compiler source: workspace structure](layout-of-the-rust-repository.md).
- Open when asking which crate drives compilation, defines shared types or implements a phase. [The `rustc_*` crates in `compiler/` and how they depend on each other](compiler-crates-and-their-dependencies.md).
- Open when compiler types carry `'tcx`, or a value should be allocated once and compared by pointer. [Memory management in rustc: arenas, interning and `tcx` lifetimes](memory-management-in-rustc.md).
- Open when following a program through `rustc` from the command line to machine code, or asking why it is built around queries. [Overview of the compiler](overview-of-the-compiler/INDEX.md).
- Open when calling, defining or understanding a compiler query, its providers, cache, cycles and incremental reuse. [Queries: demand-driven compilation](queries-demand-driven-compilation/INDEX.md).
- Open when compiler data must be written to crate metadata or the incremental cache and read back. [Serialization in rustc](serialization-in-rustc/INDEX.md).
- Open when asking which parts of `rustc` run on several threads, or making compiler code safe for `-Z threads`. [Parallel compilation](parallel-compilation/INDEX.md).
- Open when changing how `rustdoc` turns a crate into HTML, how its search works or how its output is tested. [Rustdoc internals](rustdoc-internals/INDEX.md).
- Open when building, using or changing the experimental `std::offload` support for running Rust on GPUs. [GPU offload internals](gpu-offload-internals/INDEX.md).
- Open when installing, building, debugging or changing `std::autodiff`, which differentiates Rust functions with Enzyme. [Autodiff internals](autodiff-internals/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
