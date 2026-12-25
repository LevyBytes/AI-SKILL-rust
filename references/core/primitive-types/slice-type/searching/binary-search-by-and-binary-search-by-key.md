# `slice`: `binary_search_by` and `binary_search_by_key`

## `binary_search_by`

```rust
pub fn binary_search_by<'a, F>(&'a self, f: F) -> Result<usize, usize>
where
    F: FnMut(&'a T) -> Ordering,
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_binary_search`.

Binary searches this slice with a comparator function.

The comparator function should return an order code that indicates
whether its argument is `Less`, `Equal` or `Greater` the desired
target.
If the slice is not sorted or if the comparator function does not
implement an order consistent with the sort order of the underlying
slice, the returned result is unspecified and meaningless.

If the value is found then [`Result::Ok`](../../../result/result-enum/result-enum.md) is returned, containing the
index of the matching element. If there are multiple matches, then any
one of the matches could be returned. The index is chosen
deterministically, but is subject to change in future versions of Rust.
If the value is not found then [`Result::Err`](../../../result/result-enum/result-enum.md) is returned, containing
the index where a matching element could be inserted while maintaining
sorted order.

See also [`binary_search`](binary-search.md), [`binary_search_by_key`](#binary_search_by_key), and [`partition_point`](partition-point.md).

### Examples

[About this example: four lookups, two of them without a match](binary-search.md#examples).

```rust
let s = [0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55];

let seek = 13;
assert_eq!(s.binary_search_by(|probe| probe.cmp(&seek)), Ok(9));
let seek = 4;
assert_eq!(s.binary_search_by(|probe| probe.cmp(&seek)), Err(7));
let seek = 100;
assert_eq!(s.binary_search_by(|probe| probe.cmp(&seek)), Err(13));
let seek = 1;
let r = s.binary_search_by(|probe| probe.cmp(&seek));
assert!(match r { Ok(1..=4) => true, _ => false, });
```

## `binary_search_by_key`

```rust
pub fn binary_search_by_key<'a, B, F>(&'a self, b: &B, f: F) -> Result<usize, usize>
where
    F: FnMut(&'a T) -> B,
    B: Ord,
```

`impl<T> [T]`. Stable since 1.10.0; const is nightly-only: `const_binary_search`.

Binary searches this slice with a key extraction function.

Assumes that the slice is sorted by the key, for instance with
`sort_by_key` using the same key extraction function.
If the slice is not sorted by the key, the returned result is
unspecified and meaningless.

If the value is found then [`Result::Ok`](../../../result/result-enum/result-enum.md) is returned, containing the
index of the matching element. If there are multiple matches, then any
one of the matches could be returned. The index is chosen
deterministically, but is subject to change in future versions of Rust.
If the value is not found then [`Result::Err`](../../../result/result-enum/result-enum.md) is returned, containing
the index where a matching element could be inserted while maintaining
sorted order.

See also [`binary_search`](binary-search.md), [`binary_search_by`](#binary_search_by), and [`partition_point`](partition-point.md).

### Examples

Looks up a series of four elements in a slice of pairs sorted by
their second elements. The first is found, with a uniquely
determined position; the second and third are not found; the
fourth could match any position in `[1, 4]`.

```rust
let s = [(0, 0), (2, 1), (4, 1), (5, 1), (3, 1),
         (1, 2), (2, 3), (4, 5), (5, 8), (3, 13),
         (1, 21), (2, 34), (4, 55)];

assert_eq!(s.binary_search_by_key(&13, |&(a, b)| b),  Ok(9));
assert_eq!(s.binary_search_by_key(&4, |&(a, b)| b),   Err(7));
assert_eq!(s.binary_search_by_key(&100, |&(a, b)| b), Err(13));
let r = s.binary_search_by_key(&1, |&(a, b)| b);
assert!(match r { Ok(1..=4) => true, _ => false, });
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2982).
