# `std::collections` module: when to use which collection

Module `std::collections`.

Stable since 1.0.0.

Collection types.

Rust's standard collection library provides efficient implementations of the
most common general purpose programming data structures. By using the
standard implementations, it should be possible for two libraries to
communicate without significant data conversion.

To get this out of the way: you should probably just use [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) or [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md).
These two collections cover most use cases for generic data storage and
processing. They are exceptionally good at doing what they do. All the other
collections in the standard library have specific use cases where they are
the optimal choice, but these cases are borderline *niche* in comparison.
Even when `Vec` and `HashMap` are technically suboptimal, they're probably a
good enough choice to get started.

Rust's collections can be grouped into four major categories:

* Sequences: [`Vec`](../../alloc/vec/vec-struct/vec-struct.md), [`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md), [`LinkedList`](../../alloc/collections/linked-list/linked-list-struct/linked-list-struct.md)
* Maps: [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md), [`BTreeMap`](../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md)
* Sets: [`HashSet`](hash-set/hash-set-struct/hash-set-struct.md), [`BTreeSet`](../../alloc/collections/btree-set/btree-set-struct/btree-set-struct.md)
* Misc: [`BinaryHeap`](../../alloc/collections/binary-heap/binary-heap-struct/binary-heap-struct.md)

## When Should You Use Which Collection?

These are fairly high-level and quick break-downs of when each collection
should be considered. Detailed discussions of strengths and weaknesses of
individual collections can be found on their own documentation pages.

### Use a [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) when:

* You want to collect items up to be processed or sent elsewhere later, and
  don't care about any properties of the actual values being stored.
* You want a sequence of elements in a particular order, and will only be
  appending to (or near) the end.
* You want a stack.
* You want a resizable array.
* You want a heap-allocated array.

### Use a [`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) when:

* You want a [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) that supports efficient insertion at both ends of the
  sequence.
* You want a queue.
* You want a double-ended queue (deque).

### Use a [`LinkedList`](../../alloc/collections/linked-list/linked-list-struct/linked-list-struct.md) when:

* You want a [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) or [`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) of unknown size, and can't tolerate
  amortization.
* You want to efficiently split and append lists.
* You are *absolutely* certain you *really*, *truly*, want a doubly linked
  list.

### Use a [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md) when:

* You want to associate arbitrary keys with an arbitrary value.
* You want a cache.
* You want a map, with no extra functionality.

### Use a [`BTreeMap`](../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md) when:

* You want a map sorted by its keys.
* You want to be able to get a range of entries on-demand.
* You're interested in what the smallest or largest key-value pair is.
* You want to find the largest or smallest key that is smaller or larger
  than something.

### Use the `Set` variant of any of these `Map`s when:

* You just want to remember which keys you've seen.
* There is no meaningful value to associate with your keys.
* You just want a set.

### Use a [`BinaryHeap`](../../alloc/collections/binary-heap/binary-heap-struct/binary-heap-struct.md) when:

* You want to store a bunch of elements, but only ever want to process the
  "biggest" or "most important" one at any given time.
* You want a priority queue.

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
