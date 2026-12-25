# `BinaryHeap`: looking at the greatest item with `peek` and `peek_mut`

## `peek_mut`

```rust
pub fn peek_mut(&mut self) -> Option<PeekMut<'_, T, A>>
```

`impl<T: Ord, A: Allocator> BinaryHeap<T, A>`. Stable since 1.12.0.

Returns a mutable reference to the greatest item in the binary heap, or
`None` if it is empty.

Note: If the `PeekMut` value is leaked, some heap elements might get
leaked along with it, but the remaining elements will remain a valid
heap.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();
assert!(heap.peek_mut().is_none());

heap.push(1);
heap.push(5);
heap.push(2);
if let Some(mut val) = heap.peek_mut() {
    *val = 0;
}
assert_eq!(heap.peek(), Some(&2));
```

### Time complexity

If the item is modified then the worst case time complexity is *O*(log(*n*)),
otherwise it's *O*(1).

## `peek`

```rust
#[must_use]
pub fn peek(&self) -> Option<&T>
```

`impl<T, A: Allocator> BinaryHeap<T, A>`. Stable since 1.0.0.

Returns the greatest item in the binary heap, or `None` if it is empty.

### Examples

Basic usage:

```rust
use std::collections::BinaryHeap;
let mut heap = BinaryHeap::new();
assert_eq!(heap.peek(), None);

heap.push(1);
heap.push(5);
heap.push(2);
assert_eq!(heap.peek(), Some(&5));

```

### Time complexity

Cost is *O*(1) in the worst case.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L650).
