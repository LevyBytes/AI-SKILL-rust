# `std::unsafe_binder`: `wrap_binder` and `unwrap_binder`

## `unsafe_binder` module

Module `std::unsafe_binder`, also `core::unsafe_binder`. Nightly-only: `unsafe_binders`.

Operators used to turn types into unsafe binders and back.

## `unwrap_binder!`

```rust
pub macro unwrap_binder {
    ($expr:expr) => { ... },
    ($expr:expr ; $ty:ty) => { ... },
}
```

`std::unsafe_binder::unwrap_binder`, also `core::unsafe_binder::unwrap_binder`. Nightly-only: `unsafe_binders`.

Unwrap an unsafe binder into its underlying type.

## `wrap_binder!`

```rust
pub macro wrap_binder {
    ($expr:expr) => { ... },
    ($expr:expr ; $ty:ty) => { ... },
}
```

`std::unsafe_binder::wrap_binder`, also `core::unsafe_binder::wrap_binder`. Nightly-only: `unsafe_binders`.

Wrap a type into an unsafe binder.

Source: [`unsafe_binder.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/unsafe_binder.rs).
