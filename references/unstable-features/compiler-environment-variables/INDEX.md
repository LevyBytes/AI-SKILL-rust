# Compiler environment variables

- Open when a stable or beta compiler should accept `#![feature(...)]` and `-Z` flags, for all crates or one, or when a nightly compiler should behave as stable. [`RUSTC_BOOTSTRAP` environment variable](rustc-bootstrap-variable.md).
- Open when the compiler reads `RUSTC_OVERRIDE_VERSION_STRING`: the `RUSTC_OVERRIDE_VERSION_STRING` environment variable overrides the version reported by `rustc --version`. [`RUSTC_OVERRIDE_VERSION_STRING` environment variable](rustc-override-version-string-variable.md).
- Open when compiler output lacks colors, an Apple SDK or QNX installation should be found, or a `RUSTC_` variable appears in a build log. [Compiler environment variables: `COLORTERM`, `TERM`, `SDKROOT`, `QNX_TARGET` and the undocumented ones](terminal-sdkroot-qnx-and-undocumented-variables.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
