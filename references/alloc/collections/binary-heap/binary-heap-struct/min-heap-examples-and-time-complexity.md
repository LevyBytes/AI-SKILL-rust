# `BinaryHeap`: examples, min-heaps with `Reverse` and time complexity

## Examples

```rust
use std::collections::BinaryHeap;

// Type inference lets us omit an explicit type signature (which
// would be `BinaryHeap<i32>` in this example).
let mut heap = BinaryHeap::new();

// We can use peek to look at the next item in the heap. In this case,
// there's no items in there yet so we get None.
assert_eq!(heap.peek(), None);

// Let's add some scores...
heap.push(1);
heap.push(5);
heap.push(2);

// Now peek shows the most important item in the heap.
assert_eq!(heap.peek(), Some(&5));

// We can check the length of a heap.
assert_eq!(heap.len(), 3);

// We can iterate over the items in the heap, although they are returned in
// a random order.
for x in &heap {
    println!("{x}");
}

// If we instead pop these scores, they should come back in order.
assert_eq!(heap.pop(), Some(5));
assert_eq!(heap.pop(), Some(2));
assert_eq!(heap.pop(), Some(1));
assert_eq!(heap.pop(), None);

// We can clear the heap of any remaining items.
heap.clear();

// The heap should now be empty.
assert!(heap.is_empty())
```

A `BinaryHeap` with a known list of items can be initialized from an array:

```rust
use std::collections::BinaryHeap;

let heap = BinaryHeap::from([1, 5, 2]);
```

### Min-heap

Either [`core::cmp::Reverse`](../../../../core/cmp/reverse-struct.md) or a custom [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) implementation can be used to
make `BinaryHeap` a min-heap. This makes `heap.pop()` return the smallest
value instead of the greatest one.

```rust
use std::collections::BinaryHeap;
use std::cmp::Reverse;

let mut heap = BinaryHeap::new();

// Wrap values in `Reverse`
heap.push(Reverse(1));
heap.push(Reverse(5));
heap.push(Reverse(2));

// If we pop these scores now, they should come back in the reverse order.
assert_eq!(heap.pop(), Some(Reverse(1)));
assert_eq!(heap.pop(), Some(Reverse(2)));
assert_eq!(heap.pop(), Some(Reverse(5)));
assert_eq!(heap.pop(), None);
```

## Time complexity

| [push](push.md)  | [pop](pop-and-pop-if.md#pop)         | [peek](peek-and-peek-mut.md#peek)/[peek\_mut](peek-and-peek-mut.md#peek_mut) |
|---------|---------------|--------------------|
| *O*(1)~ | *O*(log(*n*)) | *O*(1)             |

The value for `push` is an expected cost; the method documentation gives a
more detailed analysis.

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L274).
