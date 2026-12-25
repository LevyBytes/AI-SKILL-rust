# `Clone`: the derive macro

## Derivable

This trait can be used with `#[derive]` if all fields are `Clone`. The `derive`d
implementation of [`Clone`](clone-and-clone-from.md#clone) calls [`clone`](clone-and-clone-from.md#clone) on each field.

For a generic struct, `#[derive]` implements `Clone` conditionally by adding bound `Clone` on
generic parameters.

```rust
// `derive` implements Clone for Reading<T> when T is Clone.
#[derive(Clone)]
struct Reading<T> {
    frequency: T,
}
```

## `Clone` derive macro

```rust
#[derive(Clone)]
```

`core::clone::Clone`. Stable since 1.38.0.

Derive macro generating an impl of the trait `Clone`.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L194).
