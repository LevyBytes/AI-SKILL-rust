# Build script output: the `cargo::` instructions

- Open when looking for which line to print to stdout, where generated files go, or how to see a script's output. [Outputs of the build script: every `cargo::` instruction and `OUT_DIR`](all-instructions-and-out-dir.md).
- Open when a raw linker option such as a linker script has to reach all targets or only one kind of target. [`cargo::rustc-link-arg` and its `-cdylib`, `-bin`, `-bins`, `-tests`, `-examples` and `-benches` forms](rustc-link-arg.md).
- Open when a script names a static or dynamic C library and the directory where the linker should look for it. [Linking a native library: `cargo::rustc-link-lib`, `cargo::rustc-link-search` and `cargo::rustc-flags`](rustc-link-lib-link-search-and-flags.md).
- Open when a script turns on conditional compilation, or when the `unexpected_cfgs` lint complains about a name that the script sets. [Custom `cfg` values: `cargo::rustc-cfg` and `cargo::rustc-check-cfg`](rustc-cfg-and-rustc-check-cfg.md).
- Open when a value found at build time, such as a Git hash, should be read in code with `env!`. [`cargo::rustc-env=VAR=VALUE`: setting a variable for the package's compilation](rustc-env.md).
- Open when a script should fail with a readable explanation, or report a problem without stopping the build. [Messages to the user: `cargo::error` and `cargo::warning`](error-and-warning-messages.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
