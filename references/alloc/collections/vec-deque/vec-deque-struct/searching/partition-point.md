# `VecDeque`: `partition_point`

```rust
pub fn partition_point<P>(&self, pred: P) -> usize
where
    P: FnMut(&T) -> bool,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.54.0.

Returns the index of the partition point according to the given predicate
(the index of the first element of the second partition).

The deque is assumed to be partitioned according to the given predicate.
This means that all elements for which the predicate returns true are at the start of the deque
and all elements for which the predicate returns false are at the end.
For example, `[7, 15, 3, 5, 4, 12, 6]` is partitioned under the predicate `x % 2 != 0`
(all odd numbers are at the start, all even at the end).

If the deque is not partitioned, the returned result is unspecified and meaningless,
as this method performs a kind of binary search.

See also [`binary_search`](binary-search.md), [`binary_search_by`](binary-search-by-and-binary-search-by-key.md#binary_search_by), and [`binary_search_by_key`](binary-search-by-and-binary-search-by-key.md#binary_search_by_key).

## Examples

```rust
use std::collections::VecDeque;

let deque: VecDeque<_> = [1, 2, 3, 3, 5, 6, 7].into();
let i = deque.partition_point(|&x| x < 5);

assert_eq!(i, 4);
assert!(deque.iter().take(i).all(|&x| x < 5));
assert!(deque.iter().skip(i).all(|&x| !(x < 5)));
```

If you want to insert an item to a sorted deque, while maintaining
sort order:

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<_> = [0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55].into();
let num = 42;
let idx = deque.partition_point(|&x| x < num);
deque.insert(idx, num);
assert_eq!(deque, &[0, 1, 1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 42, 55]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L3487).
