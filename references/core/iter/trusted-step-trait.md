# `std::iter::TrustedStep` trait

```rust
pub unsafe trait TrustedStep: Step + Copy
```

`std::iter::TrustedStep`, also `core::iter::TrustedStep`. Nightly-only: `trusted_step`.

A type that upholds all invariants of [`Step`](step-trait/step-trait.md).

The invariants of [`Step::steps_between()`](step-trait/steps-between.md) are a superset of the invariants
of [`TrustedLen`](trusted-len-trait.md). As such, [`TrustedLen`](trusted-len-trait.md) is implemented for all range
types with the same generic type argument.

## Safety

The implementation of [`Step`](step-trait/step-trait.md) for the given type must guarantee all
invariants of all methods are upheld. See the [`Step`](step-trait/step-trait.md) trait's documentation
for details. Consumers are free to rely on the invariants in unsafe code.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/marker.rs#L118).
