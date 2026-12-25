# `std::iter`: iterating with `iter`, `iter_mut` and `into_iter`

## The three forms of iteration

There are three common methods which can create iterators from a collection:

* `iter()`, which iterates over `&T`.
* `iter_mut()`, which iterates over `&mut T`.
* `into_iter()`, which iterates over `T`.

Various things in the standard library may implement one or more of the
three, where appropriate.

## Iterating by reference

Since [`into_iter()`](into-iterator-item-and-into-iter.md#into_iter) takes `self` by value, using a `for` loop to iterate
over a collection consumes that collection. Often, you may want to iterate
over a collection without consuming it. Many collections offer methods that
provide iterators over references, conventionally called `iter()` and
`iter_mut()` respectively:

```rust
let mut values = vec![41];
for x in values.iter_mut() {
    *x += 1;
}
for x in values.iter() {
    assert_eq!(*x, 42);
}
assert_eq!(values.len(), 1); // `values` is still owned by this function.
```

If a collection type `C` provides `iter()`, it usually also implements
`IntoIterator` for `&C`, with an implementation that just calls `iter()`.
Likewise, a collection `C` that provides `iter_mut()` generally implements
`IntoIterator` for `&mut C` by delegating to `iter_mut()`. This enables a
convenient shorthand:

```rust
let mut values = vec![41];
for x in &mut values {
    //   ^ same as `values.iter_mut()`
    *x += 1;
}
for x in &values {
    //   ^ same as `values.iter()`
    assert_eq!(*x, 42);
}
assert_eq!(values.len(), 1);
```

While many collections offer `iter()`, not all offer `iter_mut()`. For
example, mutating the keys of a [`HashSet<T>`](../../std/collections/hash-set/hash-set-struct/hash-set-struct.md) could put the collection
into an inconsistent state if the key hashes change, so this collection
only offers `iter()`.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
