# `std::collections::hash_set::HashSet` struct

`std::collections::hash_set::HashSet`, also `std::collections::HashSet`.

```rust
pub struct HashSet<T, S = RandomState, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.0.0.

A [hash set](../../choosing-a-collection.md#use-the-set-variant-of-any-of-these-maps-when) implemented as a `HashMap` where the value is `()`.

As with the [`HashMap`](../../hash-map/hash-map-struct/hash-map-struct.md) type, a `HashSet` requires that the elements
implement the [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) and [`Hash`](../../../../core/hash/hash-trait/hash-trait.md) traits. This can frequently be achieved by
using `#[derive(PartialEq, Eq, Hash)]`. If you implement these yourself,
it is important that the following property holds:

```text
k1 == k2 -> hash(k1) == hash(k2)
```

In other words, if two keys are equal, their hashes must be equal.
Violating this property is a logic error.

It is also a logic error for a key to be modified in such a way that the key's
hash, as determined by the [`Hash`](../../../../core/hash/hash-trait/hash-trait.md) trait, or its equality, as determined by
the [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) trait, changes while it is in the map. This is normally only
possible through [`Cell`](../../../../core/cell/cell-struct/cell-struct.md), [`RefCell`](../../../../core/cell/ref-cell-struct/ref-cell-struct.md), global state, I/O, or unsafe code.

The behavior resulting from either logic error is not specified, but will
be encapsulated to the `HashSet` that observed the logic error and not
result in undefined behavior. This could include panics, incorrect results,
aborts, memory leaks, and non-termination.

## Examples

```rust
use std::collections::HashSet;
// Type inference lets us omit an explicit type signature (which
// would be `HashSet<String>` in this example).
let mut books = HashSet::new();

// Add some books.
books.insert("A Dance With Dragons".to_string());
books.insert("To Kill a Mockingbird".to_string());
books.insert("The Odyssey".to_string());
books.insert("The Great Gatsby".to_string());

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

The easiest way to use `HashSet` with a custom type is to derive
[`Eq`](../../../../core/cmp/eq-trait-and-derive.md) and [`Hash`](../../../../core/hash/hash-trait/hash-trait.md). We must also derive [`PartialEq`](../../../../core/cmp/partial-eq-trait/partial-eq-trait.md),
which is required if [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) is derived.

```rust
use std::collections::HashSet;
#[derive(Hash, Eq, PartialEq, Debug)]
struct Viking {
    name: String,
    power: usize,
}

let mut vikings = HashSet::new();

vikings.insert(Viking { name: "Einar".to_string(), power: 9 });
vikings.insert(Viking { name: "Einar".to_string(), power: 9 });
vikings.insert(Viking { name: "Olaf".to_string(), power: 4 });
vikings.insert(Viking { name: "Harald".to_string(), power: 8 });

// Use derived implementation to print the vikings.
for x in &vikings {
    println!("{x:?}");
}
```

A `HashSet` with a known list of items can be initialized from an array:

```rust
use std::collections::HashSet;

let viking_names = HashSet::from(["Einar", "Olaf", "Harald"]);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L126).
