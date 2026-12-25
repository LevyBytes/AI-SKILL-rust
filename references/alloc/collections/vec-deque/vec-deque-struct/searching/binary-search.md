# `VecDeque`: `binary_search`

```rust
pub fn binary_search(&self, x: &T) -> Result<usize, usize>
where
    T: Ord,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.54.0.

Binary searches this `VecDeque` for a given element.
If the `VecDeque` is not sorted, the returned result is unspecified and
meaningless.

If the value is found then [`Result::Ok`](../../../../../core/result/result-enum/result-enum.md) is returned, containing the
index of the matching element. If there are multiple matches, then any
one of the matches could be returned. If the value is not found then
[`Result::Err`](../../../../../core/result/result-enum/result-enum.md) is returned, containing the index where a matching
element could be inserted while maintaining sorted order.

See also [`binary_search_by`](binary-search-by-and-binary-search-by-key.md#binary_search_by), [`binary_search_by_key`](binary-search-by-and-binary-search-by-key.md#binary_search_by_key), and [`partition_point`](partition-point.md).

## Examples

[About this example: four lookups, two of them without a match](../../../../../core/primitive-types/slice-type/searching/binary-search.md#examples).

```rust
use std::collections::VecDeque;

let deque: VecDeque<_> = [0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55].into();

assert_eq!(deque.binary_search(&13),  Ok(9));
assert_eq!(deque.binary_search(&4),   Err(7));
assert_eq!(deque.binary_search(&100), Err(13));
let r = deque.binary_search(&1);
assert!(matches!(r, Ok(1..=4)));
```

If you want to insert an item to a sorted deque, while maintaining
sort order, consider using [`partition_point`](partition-point.md):

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<_> = [0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55].into();
let num = 42;
let idx = deque.partition_point(|&x| x <= num);
// If `num` is unique, `s.partition_point(|&x| x < num)` (with `<`) is equivalent to
// `s.binary_search(&num).unwrap_or_else(|x| x)`, but using `<=` may allow `insert`
// to shift less elements.
deque.insert(idx, num);
assert_eq!(deque, &[0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 42, 55]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L3331).
