# `std::hint::must_use` function

```rust
#[must_use]
pub const fn must_use<T>(value: T) -> T
```

`std::hint::must_use`, also `core::hint::must_use`. Nightly-only: `hint_must_use`.

An identity function that causes an `unused_must_use` warning to be
triggered if the given value is not used (returned, stored in a variable,
etc) by the caller.

This is primarily intended for use in macro-generated code, in which a
[`#[must_use]` attribute](../../language/attributes/diagnostics/must-use-syntax-messages-and-types.md) either on a type or a function would not
be convenient.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L613).
