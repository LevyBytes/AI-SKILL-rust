# `std::collections::BTreeSet` struct and its module

## `std::collections::btree_set::BTreeSet` struct

```rust
pub struct BTreeSet<T, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_set::BTreeSet`, also `std::collections::BTreeSet`, `alloc::collections::btree_set::BTreeSet`, `alloc::collections::BTreeSet`.

Stable since 1.0.0.

An ordered set based on a B-Tree.

See [`BTreeMap`](../../btree-map/btree-map-struct/btree-map-struct.md)'s documentation for a detailed discussion of this collection's performance
benefits and drawbacks.

It is a logic error for an item to be modified in such a way that the item's ordering relative
to any other item, as determined by the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) trait, changes while it is in the set. This is
normally only possible through [`Cell`](../../../../core/cell/cell-struct/cell-struct.md), [`RefCell`](../../../../core/cell/ref-cell-struct/ref-cell-struct.md), global state, I/O, or unsafe code.
The behavior resulting from such a logic error is not specified, but will be encapsulated to the
`BTreeSet` that observed the logic error and not result in undefined behavior. This could
include panics, incorrect results, aborts, memory leaks, and non-termination.

Iterators returned by [`BTreeSet::iter`](iter-and-into-iterator.md#iter) and [`BTreeSet::into_iter`](iter-and-into-iterator.md) produce their items in order, and take worst-case
logarithmic and amortized constant time per item returned.

### Examples

```rust
use std::collections::BTreeSet;

// Type inference lets us omit an explicit type signature (which
// would be `BTreeSet<&str>` in this example).
let mut books = BTreeSet::new();

// Add some books.
books.insert("A Dance With Dragons");
books.insert("To Kill a Mockingbird");
books.insert("The Odyssey");
books.insert("The Great Gatsby");

// Check for a specific one.
if !books.contains("The Winds of Winter") {
    println!("We have {} books, but The Winds of Winter ain't one.",
             books.len());
}

// Remove a book.
books.remove("The Odyssey");

// Iterate over everything.
for book in &books {
    println!("{book}");
}
```

A `BTreeSet` with a known list of items can be initialized from an array:

```rust
use std::collections::BTreeSet;

let set = BTreeSet::from([1, 2, 3]);
```

## `std::collections::btree_set` module

Module `std::collections::btree_set`, also `alloc::collections::btree_set`. Stable since 1.0.0.

An ordered set based on a B-Tree.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L78), [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/mod.rs).
