# `wasm32-wasip1`: conditionally compiling code, enabled WebAssembly features and unwinding

## Conditionally compiling code

It's recommended to conditionally compile code for this target with:

```text
#[cfg(all(target_os = "wasi", target_env = "p1"))]
```

Note that the `target_env = "p1"` condition first appeared in Rust 1.80. Prior
to Rust 1.80 the `target_env` condition was not set.

## Enabled WebAssembly features

The default set of WebAssembly features enabled for compilation is currently the
same as [`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md). See the
documentation there for more information.

## Unwinding

This target is compiled with `-Cpanic=abort` by default. For information on
using `-Cpanic=unwind` see the [documentation about unwinding for
`wasm32-unknown-unknown`](../wasm32-unknown-unknown/unwinding.md).

Source: [`wasm32-wasip1`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip1.html#conditionally-compiling-code).
