# `eii`, `unsafe_eii` and `eii_declaration` macros

## `eii!`

```rust
#[eii]
```

`core::prelude::v1::eii`. Nightly-only: `extern_item_impls`.

Externally Implementable Item: Defines an attribute macro that can override the item
this is applied to.

## `unsafe_eii!`

```rust
#[unsafe_eii]
```

`core::prelude::v1::unsafe_eii`. Nightly-only: `extern_item_impls`.

Unsafely Externally Implementable Item: Defines an unsafe attribute macro that can override
the item this is applied to.

## `eii_declaration!`

```rust
#[eii_declaration]
```

`core::prelude::v1::eii_declaration`. Nightly-only: `eii_internals`.

Impl detail of EII

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1949).
