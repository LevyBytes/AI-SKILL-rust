# `Iterator`: `eq`, `eq_by` and `ne`

## `eq`

```rust
fn eq<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialEq<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are equal to those of
another.

### Examples

```rust
assert_eq!([1].iter().eq([1].iter()), true);
assert_eq!([1].iter().eq([1, 2].iter()), false);
```

## `eq_by`

```rust
fn eq_by<I, F>(self, other: I, eq: F) -> bool
where
    Self: Sized,
    I: IntoIterator,
    F: FnMut(Self::Item, I::Item) -> bool,
```

Provided. Nightly-only: `iter_order_by`.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are equal to those of
another with respect to the specified equality function.

### Examples

```rust
#![feature(iter_order_by)]

let xs = [1, 2, 3, 4];
let ys = [1, 4, 9, 16];

assert!(xs.iter().eq_by(ys, |x, y| x * x == y));
```

## `ne`

```rust
fn ne<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialEq<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are not equal to those of
another.

### Examples

```rust
assert_eq!([1].iter().ne([1].iter()), false);
assert_eq!([1].iter().ne([1, 2].iter()), true);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3885).
