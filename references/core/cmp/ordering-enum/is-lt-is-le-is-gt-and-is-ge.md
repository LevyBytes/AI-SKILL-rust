# `Ordering`: `is_lt`, `is_le`, `is_gt` and `is_ge`

## `is_lt`

```rust
#[must_use]
pub const fn is_lt(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is the `Less` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_lt(), true);
assert_eq!(Ordering::Equal.is_lt(), false);
assert_eq!(Ordering::Greater.is_lt(), false);
```

## `is_le`

```rust
#[must_use]
pub const fn is_le(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is either the `Less` or `Equal` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_le(), true);
assert_eq!(Ordering::Equal.is_le(), true);
assert_eq!(Ordering::Greater.is_le(), false);
```

## `is_gt`

```rust
#[must_use]
pub const fn is_gt(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is the `Greater` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_gt(), false);
assert_eq!(Ordering::Equal.is_gt(), false);
assert_eq!(Ordering::Greater.is_gt(), true);
```

## `is_ge`

```rust
#[must_use]
pub const fn is_ge(self) -> bool
```

`impl Ordering`. Stable since 1.53.0; const since 1.53.0.

Returns `true` if the ordering is either the `Greater` or `Equal` variant.

### Examples

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.is_ge(), false);
assert_eq!(Ordering::Equal.is_ge(), true);
assert_eq!(Ordering::Greater.is_ge(), true);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L496).
