# `std::iter`: laziness

## Laziness

Iterators (and iterator [adapters](adapters.md#adapters)) are *lazy*. This means that
just creating an iterator doesn't _do_ a whole lot. Nothing really happens
until you call [`next`](iterator-trait/advancing/next.md). This is sometimes a source of confusion when
creating an iterator solely for its side effects. For example, the [`map`](iterator-trait/adapting/map.md)
method calls a closure on each element it iterates over:

```rust
# #![allow(unused_must_use)]
# #![allow(map_unit_fn)]
let v = vec![1, 2, 3, 4, 5];
v.iter().map(|x| println!("{x}"));
```

This will not print any values, as we only created an iterator, rather than
using it. The compiler will warn us about this kind of behavior:

```text
warning: unused result that must be used: iterators are lazy and
do nothing unless consumed
```

The idiomatic way to write a [`map`](iterator-trait/adapting/map.md) for its side effects is to use a
`for` loop or call the [`for_each`](iterator-trait/folding/for-each.md) method:

```rust
let v = vec![1, 2, 3, 4, 5];

v.iter().for_each(|x| println!("{x}"));
// or
for x in &v {
    println!("{x}");
}
```

Another common way to evaluate an iterator is to use the [`collect`](iterator-trait/collecting/collect.md)
method to produce a new collection.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
