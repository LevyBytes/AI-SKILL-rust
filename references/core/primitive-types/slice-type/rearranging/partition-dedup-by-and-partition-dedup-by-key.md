# `slice`: `partition_dedup_by` and `partition_dedup_by_key`

## `partition_dedup_by`

```rust
pub fn partition_dedup_by<F>(&mut self, same_bucket: F) -> (&mut [T], &mut [T])
where
    F: FnMut(&mut T, &mut T) -> bool,
```

`impl<T> [T]`. Nightly-only: `slice_partition_dedup`.

Moves all but the first of consecutive elements to the end of the slice that are
"equal" according to the given predicate function.

Returns two slices. The first contains no consecutive repeated elements.
The second contains all the duplicates in no specified order.

The predicate `same_bucket(x, p)` is passed references to two elements from
the slice and must determine if the elements compare equal. The element `p` occurs
*before* `x` in the slice (`[.., p, .., x, ..]`), so `same_bucket(x, p)`
is receiving them in reversed order.

If the slice is sorted, the first returned slice contains no duplicates. For more
complicated predicates however, the order (ascending vs. descending) can matter.

Both references passed to `same_bucket` are mutable.
This allows merged elements in the first slice by mutating `p` and returning `true`.

### Examples

```rust
#![feature(slice_partition_dedup)]

let mut slice = ["foo", "Foo", "BAZ", "Bar", "bar", "baz", "BAZ"];

let (dedup, duplicates) = slice.partition_dedup_by(|x, p| x.eq_ignore_ascii_case(p));

assert_eq!(dedup, ["foo", "BAZ", "Bar", "baz"]);
assert_eq!(duplicates, ["bar", "Foo", "BAZ"]);
```

## `partition_dedup_by_key`

```rust
pub fn partition_dedup_by_key<K, F>(&mut self, key: F) -> (&mut [T], &mut [T])
where
    F: FnMut(&mut T) -> K,
    K: PartialEq,
```

`impl<T> [T]`. Nightly-only: `slice_partition_dedup`.

Moves all but the first of consecutive elements to the end of the slice that resolve
to the same key.

Returns two slices. The first contains no consecutive repeated elements.
The second contains all the duplicates in no specified order.

If the slice is sorted, the first returned slice contains no duplicates.

### Examples

```rust
#![feature(slice_partition_dedup)]

let mut slice = [10, 20, 21, 30, 30, 20, 11, 13];

let (dedup, duplicates) = slice.partition_dedup_by_key(|i| *i / 10);

assert_eq!(dedup, [10, 20, 30, 20, 11]);
assert_eq!(duplicates, [21, 30, 13]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3733).
