# `PartialEq`: `eq` and `ne`

## Examples

```rust
let x: u32 = 0;
let y: u32 = 1;

assert_eq!(x == y, false);
assert_eq!(x.eq(&y), false);
```

## `eq`

```rust
#[must_use]
fn eq(&self, other: &Rhs) -> bool
```

Required. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Equality operator `==`.

Implementation of the "is equal to" operator `==`:
tests whether its arguments are equal.

## `ne`

```rust
#[must_use]
fn ne(&self, other: &Rhs) -> bool
```

Provided. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Inequality operator `!=`.

Implementation of the "is not equal to" or "is different from" operator `!=`:
tests whether its arguments are different.

### Default implementation

The default implementation of the inequality operator simply calls
the implementation of the equality operator and negates the result.

This default shouldn't be overridden without good reason,
such as when forwarding to another PartialEq implementation.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L253).
