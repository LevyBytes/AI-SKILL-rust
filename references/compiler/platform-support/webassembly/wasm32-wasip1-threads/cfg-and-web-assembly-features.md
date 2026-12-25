# `wasm32-wasip1-threads`: conditionally compiling code and enabled WebAssembly features

## Conditionally compiling code

It's recommended to conditionally compile code for this target with:

```text
#[cfg(all(target_os = "wasi", target_env = "p1", target_feature = "atomics"))]
```

Prior to Rust 1.80 the `target_env = "p1"` key was not set. Currently the
`target_feature = "atomics"` is Nightly-only. Note that the precise `#[cfg]`
necessary to detect this target may change as the target becomes more stable.

## Enabled WebAssembly features

The default set of WebAssembly features enabled for compilation includes two
more features in addition to that which
[`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md) enables:

* `bulk-memory`
* `atomics`

For more information about features see the documentation for
[`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md), but note that the
`mvp` CPU in LLVM does not support this target as it's required that
`bulk-memory`, `atomics`, and `mutable-globals` are all enabled.

Source: [`wasm32-wasip1-threads`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip1-threads.html#conditionally-compiling-code).
