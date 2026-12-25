# `Iterator`: `max_by`, `max_by_key`, `min_by` and `min_by_key`

## `max_by`

```rust
fn max_by<F>(self, compare: F) -> Option<Self::Item>
where
    Self: Sized,
    F: FnMut(&Self::Item, &Self::Item) -> Ordering,
```

Provided. Stable since 1.15.0; const is nightly-only: `const_iter`.

Returns the element that gives the maximum value with respect to the
specified comparison function.

If several elements are equally maximum, the last element is
returned. If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

### Examples

```rust
let a = [-3_i32, 0, 1, 5, -10];
assert_eq!(a.into_iter().max_by(|x, y| x.cmp(y)).unwrap(), 5);
```

## `max_by_key`

```rust
fn max_by_key<B: Ord, F>(self, f: F) -> Option<Self::Item>
where
    Self: Sized,
    F: FnMut(&Self::Item) -> B,
```

Provided. Stable since 1.6.0.

Returns the element that gives the maximum value from the
specified function.

If several elements are equally maximum, the last element is
returned. If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

### Examples

```rust
let a = [-3_i32, 0, 1, 5, -10];
assert_eq!(a.into_iter().max_by_key(|x| x.abs()).unwrap(), -10);
```

## `min_by`

```rust
fn min_by<F>(self, compare: F) -> Option<Self::Item>
where
    Self: Sized,
    F: FnMut(&Self::Item, &Self::Item) -> Ordering,
```

Provided. Stable since 1.15.0; const is nightly-only: `const_iter`.

Returns the element that gives the minimum value with respect to the
specified comparison function.

If several elements are equally minimum, the first element is
returned. If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

### Examples

```rust
let a = [-3_i32, 0, 1, 5, -10];
assert_eq!(a.into_iter().min_by(|x, y| x.cmp(y)).unwrap(), -10);
```

## `min_by_key`

```rust
fn min_by_key<B: Ord, F>(self, f: F) -> Option<Self::Item>
where
    Self: Sized,
    F: FnMut(&Self::Item) -> B,
```

Provided. Stable since 1.6.0.

Returns the element that gives the minimum value from the
specified function.

If several elements are equally minimum, the first element is
returned. If the iterator is empty, [`None`](../../../option/option-enum/option-enum.md) is returned.

### Examples

```rust
let a = [-3_i32, 0, 1, 5, -10];
assert_eq!(a.into_iter().min_by_key(|x| x.abs()).unwrap(), 0);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3338).
