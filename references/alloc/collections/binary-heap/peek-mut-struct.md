# `std::collections::binary_heap::PeekMut` struct

```rust
pub struct PeekMut<'a, T: 'a + Ord, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::PeekMut`, also `alloc::collections::binary_heap::PeekMut`. Stable since 1.12.0.

Structure wrapping a mutable reference to the greatest item on a
`BinaryHeap`.

This `struct` is created by the [`peek_mut`](binary-heap-struct/peek-and-peek-mut.md#peek_mut) method on [`BinaryHeap`](binary-heap-struct/binary-heap-struct.md). See
its documentation for more.

## `refresh`

```rust
#[must_use = "is equivalent to dropping and getting a new PeekMut except for return information"]
pub fn refresh(&mut self) -> bool
```

`impl<'a, T: Ord, A: Allocator> PeekMut<'a, T, A>`. Nightly-only: `binary_heap_peek_mut_refresh`.

Sifts the current element to its new position.

Afterwards refers to the new element. Returns if the element changed.

### Examples

The condition can be used to upper bound all elements in the heap. When only few elements
are affected, the heap's sort ensures this is faster than a reconstruction from the raw
element list and requires no additional allocation.

```rust
#![feature(binary_heap_peek_mut_refresh)]
use std::collections::BinaryHeap;

let mut heap: BinaryHeap<u32> = (0..128).collect();
let mut peek = heap.peek_mut().unwrap();

loop {
    *peek = 99;

    if !peek.refresh() {
        break;
    }
}

// Post condition, this is now an upper bound.
assert!(*peek < 100);
```

When the element remains the maximum after modification, the peek remains unchanged:

```rust
#![feature(binary_heap_peek_mut_refresh)]
use std::collections::BinaryHeap;

let mut heap: BinaryHeap<u32> = [1, 2, 3].into();
let mut peek = heap.peek_mut().unwrap();

assert_eq!(*peek, 3);
*peek = 42;

// When we refresh, the peek is updated to the new maximum.
assert!(!peek.refresh(), "42 is even larger than 3");
assert_eq!(*peek, 42);
```

## `pop`

```rust
pub fn pop(this: PeekMut<'a, T, A>) -> T
```

`impl<'a, T: Ord, A: Allocator> PeekMut<'a, T, A>`. Stable since 1.18.0.

Removes the peeked value from the heap and returns it.

## Trait implementations

```rust
impl<T: Ord + Debug, A: Allocator> Debug for PeekMut<'_, T, A>
impl<T: Ord, A: Allocator> Drop for PeekMut<'_, T, A>
impl<T: Ord, A: Allocator> Deref for PeekMut<'_, T, A>
impl<T: Ord, A: Allocator> DerefMut for PeekMut<'_, T, A>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L289).
