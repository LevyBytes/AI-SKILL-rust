# `slice`: `is_sorted`, `is_sorted_by` and `is_sorted_by_key`

## `is_sorted`

```rust
#[must_use]
pub fn is_sorted(&self) -> bool
where
    T: PartialOrd,
```

`impl<T> [T]`. Stable since 1.82.0.

Checks if the elements of this slice are sorted.

That is, for each element `a` and its following element `b`, `a <= b` must hold. If the
slice yields exactly zero or one element, `true` is returned.

Note that if `Self::Item` is only `PartialOrd`, but not `Ord`, the above definition
implies that this function returns `false` if any two consecutive items are not
comparable.

### Examples

```rust
let empty: [i32; 0] = [];

assert!([1, 2, 2, 9].is_sorted());
assert!(![1, 3, 2, 4].is_sorted());
assert!([0].is_sorted());
assert!(empty.is_sorted());
assert!(![0.0, 1.0, f32::NAN].is_sorted());
```

## `is_sorted_by`

```rust
#[must_use]
pub fn is_sorted_by<'a, F>(&'a self, compare: F) -> bool
where
    F: FnMut(&'a T, &'a T) -> bool,
```

`impl<T> [T]`. Stable since 1.82.0.

Checks if the elements of this slice are sorted using the given comparator function.

Instead of using `PartialOrd::partial_cmp`, this function uses the given `compare`
function to determine whether two elements are to be considered in sorted order.

### Examples

```rust
assert!([1, 2, 2, 9].is_sorted_by(|a, b| a <= b));
assert!(![1, 2, 2, 9].is_sorted_by(|a, b| a < b));

assert!([0].is_sorted_by(|a, b| true));
assert!([0].is_sorted_by(|a, b| false));

let empty: [i32; 0] = [];
assert!(empty.is_sorted_by(|a, b| false));
assert!(empty.is_sorted_by(|a, b| true));
```

## `is_sorted_by_key`

```rust
#[must_use]
pub fn is_sorted_by_key<'a, F, K>(&'a self, f: F) -> bool
where
    F: FnMut(&'a T) -> K,
    K: PartialOrd,
```

`impl<T> [T]`. Stable since 1.82.0.

Checks if the elements of this slice are sorted using the given key extraction function.

Instead of comparing the slice's elements directly, this function compares the keys of the
elements, as determined by `f`. Apart from that, it's equivalent to [`is_sorted`](#is_sorted); see its
documentation for more information.

### Examples

```rust
assert!(["c", "bb", "aaa"].is_sorted_by_key(|s| s.len()));
assert!(![-2i32, -1, 0, 3].is_sorted_by_key(|n| n.abs()));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4746).
