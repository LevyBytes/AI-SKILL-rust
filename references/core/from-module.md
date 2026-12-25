# `core::from` module and `#[derive(From)]`

## `from` module

Module `core::from`. Nightly-only: `derive_from`.

Unstable module containing the unstable `From` derive macro.

## `#[derive(From)]`

```rust
#[derive(From)]
```

`core::from::From`. Nightly-only: `derive_from`.

Derive macro generating an impl of the trait `From`.
Currently, it can only be used on single-field structs.

Source: [`core`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/lib.rs#L213), [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs).
