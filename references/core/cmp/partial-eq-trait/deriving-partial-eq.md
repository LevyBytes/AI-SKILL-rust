# `PartialEq`: what `#[derive]` compares

## Derivable

This trait can be used with `#[derive]`. When `derive`d on structs, two
instances are equal if all fields are equal, and not equal if any fields
are not equal. When `derive`d on enums, two instances are equal if they
are the same variant and all fields are equal.

## `PartialEq` derive macro

```rust
#[derive(PartialEq)]
```

`core::cmp::PartialEq`. Stable since 1.38.0.

Derive macro generating an impl of the trait [`PartialEq`](partial-eq-trait.md).
The behavior of this macro is described in detail [here](#derivable).

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L253).
