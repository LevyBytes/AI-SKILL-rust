# How to build and run the compiler

- Open when the shortest command sequence is wanted to clone, configure, build and test a changed compiler. [Quickstart: from clone to a running compiler](quickstart.md).
- Open when checking whether a machine has the software, disk space, memory and cores to build the compiler. [Prerequisites: dependencies and hardware](prerequisites.md).
- Open when cloning `rust-lang/rust` over a slow connection or with little disk space. [Get the source code: full, partial and shallow clones](get-the-source-code.md).
- Open when invoking the `rust` repository's build tool from a Unix shell, PowerShell or the Windows command prompt, or from a subdirectory. [What is bootstrap? Running it with `./x`, `x.py` or the `x` tool](running-bootstrap-with-x.md).
- Open when configuring a compiler build for the first time or choosing a profile from `src/bootstrap/defaults`. [Create a `bootstrap.toml` with `./x setup`](create-a-bootstrap-toml.md).
- Open when building only the compiler, the standard library or `rustdoc` at a given stage. [Common `x` commands: `check`, `build`, `test` and `fmt`](common-x-commands.md).
- Open when building everything at stage 2, running one test directory or starting over with an empty build directory. [Other `x` commands: full builds, tests and `./x clean`](other-x-commands-and-clean.md).
- Open when running a freshly built compiler as `rustc +stage1`, linked with `rustup toolchain link`. [Creating a rustup toolchain from a local build](creating-a-rustup-toolchain.md).
- Open when the built compiler must also produce code for another target through `--target` or `build.target`. [Building targets for cross-compilation](building-targets-for-cross-compilation.md).
- Open when building or improving the docs of `std`, a book or internal compiler items locally. [Building documentation with `./x doc`](building-documentation.md).
- Open when packaging the compiler for distribution or installing Rust from source into a chosen `DESTDIR`. [Build distribution artifacts with `./x dist` and `./x install`](build-distribution-artifacts.md).
- Open when packaging a faster `rustc` through `rust.lto`, `jemalloc`, `rust.codegen-units` or `target_cpu`. [Optimized build of the compiler: LTO, allocator, codegen units and instruction set](optimized-build-options.md).
- Open when a `rustc` build should be tuned with PGO and BOLT the way distributed releases are. [Optimized build of the compiler: profile-guided optimization with `opt-dist`](optimized-build-with-pgo-and-bolt.md).
- Open when compiler builds fill the disk or exceed a dev-desktop quota and old directories or toolchains should go. [Remarks on disk space used by builds](disk-space.md).
- Open when `./x test library/std` fails because a downloaded compiler is in use and the option must be turned off for that run. [How to build and run the compiler: broken library tests with `download-rustc`](download-rustc-and-library-tests.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
