# `std::cmp::ClampBounds` trait

```rust
pub trait ClampBounds<T>: Sized
```

`std::cmp::ClampBounds`, also `core::cmp::ClampBounds`. Nightly-only: `clamp_bounds`; const is nightly-only: `clamp_bounds`.

Trait for ranges supported by [`Ord::clamp_to`](ord-trait/clamp-and-clamp-to.md#clamp_to).

## `clamp`

```rust
fn clamp(self, value: T) -> T
```

Required. Nightly-only: `clamp_bounds`; const is nightly-only: `clamp_bounds`.

The implementation of [`Ord::clamp_to`](ord-trait/clamp-and-clamp-to.md#clamp_to).

Source: [`clamp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp/clamp.rs#L7).
