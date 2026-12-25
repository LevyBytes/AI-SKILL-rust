# `LinkedList`: `extract_if`

```rust
pub fn extract_if<F>(&mut self, filter: F) -> ExtractIf<'_, T, F, A>
where
    F: FnMut(&mut T) -> bool,
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.87.0.

Creates an iterator which uses a closure to determine if an element should be removed.

If the closure returns `true`, the element is removed from the list and
yielded. If the closure returns `false`, or panics, the element remains
in the list and will not be yielded.

If the returned `ExtractIf` is not exhausted, e.g. because it is dropped without iterating
or the iteration short-circuits, then the remaining elements will be retained.
Use `extract_if().for_each(drop)` if you do not need the returned iterator.

The iterator also lets you mutate the value of each element in the
closure, regardless of whether you choose to keep or remove it.

## Examples

Splitting a list into even and odd values, reusing the original list:

```rust
use std::collections::LinkedList;

let mut numbers: LinkedList<u32> = LinkedList::new();
numbers.extend(&[1, 2, 3, 4, 5, 6, 8, 9, 11, 13, 14, 15]);

let evens = numbers.extract_if(|x| *x % 2 == 0).collect::<LinkedList<_>>();
let odds = numbers;

assert_eq!(evens.into_iter().collect::<Vec<_>>(), vec![2, 4, 6, 8, 14]);
assert_eq!(odds.into_iter().collect::<Vec<_>>(), vec![1, 3, 5, 9, 11, 13, 15]);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1180).
