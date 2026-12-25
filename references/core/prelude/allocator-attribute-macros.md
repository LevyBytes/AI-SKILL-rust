# `#[global_allocator]` and `#[alloc_error_handler]` macros

## `alloc_error_handler!`

```rust
#[alloc_error_handler]
```

`core::prelude::v1::alloc_error_handler`. Nightly-only: `alloc_error_handler`.

Attribute macro applied to a function to register it as a handler for allocation failure.

See also [`std::alloc::handle_alloc_error`](../../alloc/allocation/handle-alloc-error-function.md).

## `global_allocator!`

```rust
#[global_allocator]
```

`core::prelude::v1::global_allocator`. Stable since 1.28.0.

Attribute macro applied to a static to register it as a global allocator.

See also [`std::alloc::GlobalAlloc`](../alloc/global-alloc-trait/global-alloc-trait.md).

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1869).
