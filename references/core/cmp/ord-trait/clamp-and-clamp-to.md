# `Ord`: `clamp` and `clamp_to`

## `clamp`

```rust
#[must_use]
fn clamp(self, min: Self, max: Self) -> Self
where
    Self: Sized,
```

Provided. Stable since 1.50.0; const is nightly-only: `const_cmp`.

Restrict a value to a certain interval.

Returns `max` if `self` is greater than `max`, and `min` if `self` is
less than `min`. Otherwise this returns `self`.

### Panics

Panics if `min > max`.

### Examples

```rust
assert_eq!((-3).clamp(-2, 1), -2);
assert_eq!(0.clamp(-2, 1), 0);
assert_eq!(2.clamp(-2, 1), 1);
```

## `clamp_to`

```rust
#[must_use]
fn clamp_to<R>(self, range: R) -> Self
where
    Self: Sized,
    R: ClampBounds<Self>,
```

Provided. Nightly-only: `clamp_to`; const is nightly-only: `const_cmp`.

Restrict a value to a certain range.

This is equal to `max`, `min`, or `clamp`, depending on whether the range is `min..`,
`..=max`, or `min..=max`, respectively. Exclusive ranges are not permitted.

### Panics

Panics on `min..=max` if `min > max`.

### Examples

```rust
#![feature(clamp_to)]
assert_eq!((-3).clamp_to(-2..=1), -2);
assert_eq!(0.clamp_to(-2..=1), 0);
assert_eq!(2.clamp_to(..=1), 1);
assert_eq!(5.clamp_to(7..), 7);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1162).
