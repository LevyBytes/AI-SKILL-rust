# `Ordering`: `is_eq` and `is_ne`

## `is_eq`

```rust
#[must_use]
pub const fn is_eq(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is the `Equal` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_eq(), false);
assert_eq!(Ordering::Equal.is_eq(), true);
assert_eq!(Ordering::Greater.is_eq(), false);
```

## `is_ne`

```rust
#[must_use]
pub const fn is_ne(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is not the `Equal` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_ne(), true);
assert_eq!(Ordering::Equal.is_ne(), false);
assert_eq!(Ordering::Greater.is_ne(), true);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L454).
