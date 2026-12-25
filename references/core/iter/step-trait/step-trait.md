# `std::iter::Step` trait

`std::iter::Step`, also `core::iter::Step`.

```rust
pub trait Step: Clone + PartialOrd + Sized
```

Nightly-only: `step_trait`; const is nightly-only: `step_trait`.

Objects that have a notion of *successor* and *predecessor* operations.

The *successor* operation moves towards values that compare greater.
The *predecessor* operation moves towards values that compare lesser.

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/range.rs#L34).
