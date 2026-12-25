# `wasm32-wasip3`: conditionally compiling code and enabled WebAssembly features

## Conditionally compiling code

It's recommended to conditionally compile code for this target with:

```text
#[cfg(all(target_os = "wasi", target_env = "p3"))]
```

## Enabled WebAssembly features

The default set of WebAssembly features enabled for compilation is currently the
same as [`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md). See the
documentation there for more information.

Source: [`wasm32-wasip3`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip3.html#conditionally-compiling-code).
