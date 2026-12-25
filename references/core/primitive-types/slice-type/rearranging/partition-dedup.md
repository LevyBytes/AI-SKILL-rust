# `slice`: `partition_dedup`

```rust
pub fn partition_dedup(&mut self) -> (&mut [T], &mut [T])
where
    T: PartialEq,
```

`impl<T> [T]`. Nightly-only: `slice_partition_dedup`.

Moves all consecutive repeated elements to the end of the slice according to the
[`PartialEq`](../../../cmp/partial-eq-trait/partial-eq-trait.md) trait implementation.

Returns two slices. The first contains no consecutive repeated elements.
The second contains all the duplicates in no specified order.

If the slice is sorted, the first returned slice contains no duplicates.

## Examples

```rust
#![feature(slice_partition_dedup)]

let mut slice = [1, 2, 2, 3, 3, 2, 1, 1];

let (dedup, duplicates) = slice.partition_dedup();

assert_eq!(dedup, [1, 2, 3, 2, 1]);
assert_eq!(duplicates, [2, 3, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L3695).
