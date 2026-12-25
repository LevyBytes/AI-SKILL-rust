# `Iterator`: `lt`, `le`, `gt` and `ge`

## `lt`

```rust
fn lt<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialOrd<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison)
less than those of another.

### Examples

```rust
assert_eq!([1].iter().lt([1].iter()), false);
assert_eq!([1].iter().lt([1, 2].iter()), true);
assert_eq!([1, 2].iter().lt([1].iter()), false);
assert_eq!([1, 2].iter().lt([1, 2].iter()), false);
```

## `le`

```rust
fn le<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialOrd<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison)
less or equal to those of another.

### Examples

```rust
assert_eq!([1].iter().le([1].iter()), true);
assert_eq!([1].iter().le([1, 2].iter()), true);
assert_eq!([1, 2].iter().le([1].iter()), false);
assert_eq!([1, 2].iter().le([1, 2].iter()), true);
```

## `gt`

```rust
fn gt<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialOrd<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison)
greater than those of another.

### Examples

```rust
assert_eq!([1].iter().gt([1].iter()), false);
assert_eq!([1].iter().gt([1, 2].iter()), false);
assert_eq!([1, 2].iter().gt([1].iter()), true);
assert_eq!([1, 2].iter().gt([1, 2].iter()), false);
```

## `ge`

```rust
fn ge<I>(self, other: I) -> bool
where
    I: IntoIterator,
    Self::Item: PartialOrd<I::Item>,
    Self: Sized,
```

Provided. Stable since 1.5.0.

Determines if the elements of this [`Iterator`](../iterator-trait-and-item.md) are [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison)
greater than or equal to those of another.

### Examples

```rust
assert_eq!([1].iter().ge([1].iter()), true);
assert_eq!([1].iter().ge([1, 2].iter()), false);
assert_eq!([1, 2].iter().ge([1].iter()), true);
assert_eq!([1, 2].iter().ge([1, 2].iter()), true);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3961).
