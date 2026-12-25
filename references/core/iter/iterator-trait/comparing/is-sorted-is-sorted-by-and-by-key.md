# `Iterator`: `is_sorted`, `is_sorted_by` and `is_sorted_by_key`

## `is_sorted`

```rust
fn is_sorted(self) -> bool
where
    Self: Sized,
    Self::Item: PartialOrd,
```

Provided. Stable since 1.82.0; const is nightly-only: `const_iter`.

Checks if the elements of this iterator are sorted.

That is, for each element `a` and its following element `b`, `a <= b` must hold. If the
iterator yields exactly zero or one element, `true` is returned.

Note that if `Self::Item` is only `PartialOrd`, but not `Ord`, the above definition
implies that this function returns `false` if any two consecutive items are not
comparable.

### Examples

```rust
assert!([1, 2, 2, 9].iter().is_sorted());
assert!(![1, 3, 2, 4].iter().is_sorted());
assert!([0].iter().is_sorted());
assert!(std::iter::empty::<i32>().is_sorted());
assert!(![0.0, 1.0, f32::NAN].iter().is_sorted());
```

## `is_sorted_by`

```rust
fn is_sorted_by<F>(self, compare: F) -> bool
where
    Self: Sized,
    F: FnMut(&Self::Item, &Self::Item) -> bool,
```

Provided. Stable since 1.82.0; const is nightly-only: `const_iter`.

Checks if the elements of this iterator are sorted using the given comparator function.

Instead of using `PartialOrd::partial_cmp`, this function uses the given `compare`
function to determine whether two elements are to be considered in sorted order.

### Examples

```rust
assert!([1, 2, 2, 9].iter().is_sorted_by(|a, b| a <= b));
assert!(![1, 2, 2, 9].iter().is_sorted_by(|a, b| a < b));

assert!([0].iter().is_sorted_by(|a, b| true));
assert!([0].iter().is_sorted_by(|a, b| false));

assert!(std::iter::empty::<i32>().is_sorted_by(|a, b| false));
assert!(std::iter::empty::<i32>().is_sorted_by(|a, b| true));
```

## `is_sorted_by_key`

```rust
fn is_sorted_by_key<F, K>(self, f: F) -> bool
where
    Self: Sized,
    F: FnMut(Self::Item) -> K,
    K: PartialOrd,
```

Provided. Stable since 1.82.0.

Checks if the elements of this iterator are sorted using the given key extraction
function.

Instead of comparing the iterator's elements directly, this function compares the keys of
the elements, as determined by `f`. Apart from that, it's equivalent to [`is_sorted`](#is_sorted); see
its documentation for more information.

### Examples

```rust
assert!(["c", "bb", "aaa"].iter().is_sorted_by_key(|s| s.len()));
assert!(![-2i32, -1, 0, 3].iter().is_sorted_by_key(|n| n.abs()));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L4056).
