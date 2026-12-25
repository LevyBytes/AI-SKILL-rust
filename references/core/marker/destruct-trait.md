# `std::marker::Destruct` trait

```rust
pub trait Destruct: PointeeSized
```

`std::marker::Destruct`, also `core::marker::Destruct`. Nightly-only: `const_destruct`; const is nightly-only: `const_destruct`.

A marker for types that can be dropped.

This should be used for `[const]` bounds,
as non-const bounds will always hold for every type.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1063).
