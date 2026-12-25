# Compiler environment variables: `COLORTERM`, `TERM`, `SDKROOT`, `QNX_TARGET` and the undocumented ones

## `COLORTERM`

This environment variable is used by [`-Zterminal-urls`](../compiler-flags/analysis-and-incremental/temporary-files-caches-and-terminal-links.md) to detect if URLs are supported by the terminal emulator.

## `TERM`

This environment variable is used by [`-Zterminal-urls`](../compiler-flags/analysis-and-incremental/temporary-files-caches-and-terminal-links.md) to detect if URLs are supported by the terminal emulator.

## `SDKROOT`

This environment variable is used on Apple targets.
It is passed through to the linker (currently either directly or via the `-syslibroot` flag).

Note that this variable is not always respected. When the SDKROOT is clearly wrong (e.g. when the platform of the SDK does not match the `--target` used by rustc), this is ignored and rustc does its own detection.

## `QNX_TARGET`

This environment variable is mandatory when linking on `nto-qnx*_iosock` platforms. It is used to determine an `-L` path to pass to the QNX linker.

You should [set this variable](https://www.qnx.com/developers/docs/qsc/com.qnx.doc.qsc.inst_larg_org/topic/build_server_developer_steps.html) by running `source qnxsdp-env.sh`.
See [the QNX docs](https://www.qnx.com/developers/docs/7.1/#com.qnx.doc.neutrino.io_sock/topic/migrate_app.html.) for more background information.

## Undocumented compiler environment variables

Upstream lists these variables without a description. They have no tracking issue, and are therefore likely internal to the compiler, not being intended for general use.

- `RUST_BACKTRACE`
- `RUST_DEP_GRAPH`
- `RUST_DEP_GRAPH_FILTER`
- `RUST_FORBID_DEP_GRAPH_EDGE`
- `RUST_MIN_STACK`
- `RUST_TARGET_PATH`
- `RUSTC_BLESS`
- `RUSTC_BREAK_ON_ICE`
- `RUSTC_CTFE_BACKTRACE`
- `RUSTC_FORCE_RUSTC_VERSION`
- `RUSTC_GRAPHVIZ_FONT`
- `RUSTC_ICE`
- `RUSTC_LOG`
- `RUSTC_WINDOWS_RC`
- `UNSTABLE_RUSTDOC_TEST_LINE`
- `UNSTABLE_RUSTDOC_TEST_PATH`

Source: [`COLORTERM`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/COLORTERM.html), [`TERM`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/TERM.html), [`SDKROOT`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/SDKROOT.html), [`QNX_TARGET`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/QNX_TARGET.html), [`RUST_BACKTRACE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_BACKTRACE.html), [`RUST_DEP_GRAPH`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_DEP_GRAPH.html), [`RUST_DEP_GRAPH_FILTER`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_DEP_GRAPH_FILTER.html), [`RUST_FORBID_DEP_GRAPH_EDGE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_FORBID_DEP_GRAPH_EDGE.html), [`RUST_MIN_STACK`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_MIN_STACK.html), [`RUST_TARGET_PATH`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUST_TARGET_PATH.html), [`RUSTC_BLESS`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_BLESS.html), [`RUSTC_BREAK_ON_ICE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_BREAK_ON_ICE.html), [`RUSTC_CTFE_BACKTRACE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_CTFE_BACKTRACE.html), [`RUSTC_FORCE_RUSTC_VERSION`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_FORCE_RUSTC_VERSION.html), [`RUSTC_GRAPHVIZ_FONT`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_GRAPHVIZ_FONT.html), [`RUSTC_ICE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_ICE.html), [`RUSTC_LOG`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_LOG.html), [`RUSTC_WINDOWS_RC`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/RUSTC_WINDOWS_RC.html), [`UNSTABLE_RUSTDOC_TEST_LINE`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/UNSTABLE_RUSTDOC_TEST_LINE.html), [`UNSTABLE_RUSTDOC_TEST_PATH`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-environment-variables/UNSTABLE_RUSTDOC_TEST_PATH.html).
