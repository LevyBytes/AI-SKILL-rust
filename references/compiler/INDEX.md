# The rustc Book

[Area overview](README.md).

- Open when choosing or reading a flag passed to `rustc`, in `RUSTFLAGS` or by Cargo: inputs, outputs, linking, lints, diagnostics, `-C` codegen and `--print` options. [Command-line arguments of `rustc`](command-line-arguments/INDEX.md).
- Open when setting how strictly `rustc` treats warnings: levels, attributes, flags, precedence, groups and caps. [Lints and lint levels](lints/INDEX.md).
- Open when `rustc` prints a lint name and its cause, default level or fix is needed. [Every built-in lint](lint-list/INDEX.md).
- Open when a tool parses `rustc --error-format=json`: diagnostics, artifacts, future-incompatibility, unused dependencies or section timings. [JSON Output](json-output/INDEX.md).
- Open when running or writing Rust tests and the options after `cargo test --` matter. [Tests: the libtest harness](tests/INDEX.md).
- Open when cross-compiling, listing the targets of a compiler or defining a custom one in JSON. [Targets](targets/INDEX.md).
- Open when a program should be optimized with data from a typical run, by instrumentation or by sampling with `perf`. [Profile-guided Optimization](profile-guided-optimization/INDEX.md).
- Open when measuring which Rust code or tests run, with `-C instrument-coverage`, `llvm-profdata` and `llvm-cov`. [Instrumentation-based Code Coverage](instrumentation-based-code-coverage/INDEX.md).
- Open when optimizing across Rust and C, C++ or Fortran code at link time. [Linker-plugin-based LTO](linker-plugin-based-lto/INDEX.md).
- Open when `rustc` or Cargo reports an unexpected `cfg` name or value, or when a build must declare the `cfg` names it uses. [Checking conditional configurations with `--check-cfg`](checking-conditional-configurations/INDEX.md).
- Open when builds must be reproducible or free of local folder names, and the exact behavior of remapping matters. [Remap source paths](remap-source-paths/INDEX.md).
- Open when hardening a Rust binary or checking which protections `rustc` applies: PIE, RELRO, stack probes, overflow checks, CFI and shadow stacks. [Exploit Mitigations](exploit-mitigations/INDEX.md).
- Open when reading, demangling or controlling symbol names such as `_RNvCs1234_7mycrate3foo` in a binary. [Symbol Mangling](symbol-mangling/INDEX.md).
- Open when checking a target triple's tier, requirements or maintainers, or how to build, test and link C code for it. [Platform support](platform-support/INDEX.md).
- Open when calling `rustc` directly for the first time: what it does, how Cargo calls it, and why only the crate root is passed. [What is rustc?](what-is-rustc.md).
- Open when `rustc` warns that it failed to connect to the jobserver in `MAKEFLAGS`, or when a build system must limit how many threads `rustc` starts. [Jobserver: sharing parallelism between `rustc` and GNU Make, CMake or another build system](jobserver.md).
- Open when looking for the guide to compiler development or for the source of the rustc book itself. [Contributing to rustc](contributing-to-rustc.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
