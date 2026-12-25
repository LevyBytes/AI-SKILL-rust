# `rustc_driver` and `rustc_interface`

- Open when choosing between `run_compiler` with `Callbacks` and the lower level API. [`rustc_driver` and `rustc_interface`: running the compiler as a library](driver-and-interface-crates.md).
- Open when linking fails with `unable to find library -lLLVM` or `rustc-dev` and `llvm-tools` must be installed. [External `rustc_driver`s: `rustc_private` with official and custom toolchains](rustc-private-toolchains.md).
- Open when an editor does not recognize `rustc_*` crates in a tool that lives outside the compiler tree. [Configuring `rust-analyzer` for out-of-tree projects](rust-analyzer-for-rustc-private.md).
- Open when compiler API docs are needed for the latest or for one older nightly. [Getting nightly documentation for `rustc_private`](nightly-documentation-for-rustc-private.md).
- Open when getting the type of an expression from a `TyCtxt` in the `after_analysis` callback. [Example: type checking through `rustc_driver`](example-type-checking.md).
- Open when compiler errors should be captured in a buffer instead of printed to stderr. [Example: getting diagnostics through `rustc_interface`](example-getting-diagnostics.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
