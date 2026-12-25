# `std::collections`: iterating with `iter`, `iter_mut` and `into_iter`

## Iterators

[Iterators](../../core/iter/iter-module-and-organization.md)
are a powerful and robust mechanism used throughout Rust's
standard libraries. Iterators provide a sequence of values in a generic,
safe, efficient and convenient way. The contents of an iterator are usually
*lazily* evaluated, so that only the values that are actually needed are
ever actually produced, and no allocation need be done to temporarily store
them. Iterators are primarily consumed using a `for` loop, although many
functions also take iterators where a collection or sequence of values is
desired.

All of the standard collections provide several iterators for performing
bulk manipulation of their contents. The three primary iterators almost
every collection should provide are `iter`, `iter_mut`, and `into_iter`.
Some of these are not provided on collections where it would be unsound or
unreasonable to provide them.

`iter` provides an iterator of immutable references to all the contents of a
collection in the most "natural" order. For sequence collections like [`Vec`](../../alloc/vec/vec-struct/vec-struct.md),
this means the items will be yielded in increasing order of index starting
at 0. For ordered collections like [`BTreeMap`](../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md), this means that the items
will be yielded in sorted order. For unordered collections like [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md),
the items will be yielded in whatever order the internal representation made
most convenient. This is great for reading through all the contents of the
collection.

```rust
let vec = vec![1, 2, 3, 4];
for x in vec.iter() {
   println!("vec contained {x:?}");
}
```

`iter_mut` provides an iterator of *mutable* references in the same order as
`iter`. This is great for mutating all the contents of the collection.

```rust
let mut vec = vec![1, 2, 3, 4];
for x in vec.iter_mut() {
   *x += 1;
}
```

`into_iter` transforms the actual collection into an iterator over its
contents by-value. This is great when the collection itself is no longer
needed, and the values are needed elsewhere. Using `extend` with `into_iter`
is the main way that contents of one collection are moved into another.
`extend` automatically calls `into_iter`, and takes any [`T: IntoIterator`](../../core/iter/into-iterator-trait.md).
Calling `collect` on an iterator itself is also a great way to convert one
collection into another. Both of these methods should internally use the
capacity management tools discussed in the previous section to do this as
efficiently as possible.

```rust
let mut vec1 = vec![1, 2, 3, 4];
let vec2 = vec![10, 20, 30, 40];
vec1.extend(vec2);
```

```rust
use std::collections::VecDeque;

let vec = [1, 2, 3, 4];
let buf: VecDeque<_> = vec.into_iter().collect();
```

Iterators also provide a series of *adapter* methods for performing common
threads to sequences. Among the adapters are functional favorites like `map`,
`fold`, `skip` and `take`. Of particular interest to collections is the
`rev` adapter, which reverses any iterator that supports this operation. Most
collections provide reversible iterators as the way to iterate over them in
reverse order.

```rust
let vec = vec![1, 2, 3, 4];
for x in vec.iter().rev() {
   println!("vec contained {x:?}");
}
```

Several other collection methods also return iterators to yield a sequence
of results but avoid allocating an entire collection to store the result in.
This provides maximum flexibility as
[`collect`](../../core/iter/iterator-trait/collecting/collect.md) or
[`extend`](../../core/iter/extend-trait.md) can be called to
"pipe" the sequence into any collection if desired. Otherwise, the sequence
can be looped over with a `for` loop. The iterator can also be discarded
after partial use, preventing the computation of the unused items.

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
