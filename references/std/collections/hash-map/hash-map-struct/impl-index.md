# `HashMap`: `Index` with square brackets

```rust
impl<K, Q, V, S, A> Index<&Q> for HashMap<K, V, S, A> where K: Eq + Hash + Borrow<Q>, Q: Eq + Hash + ?Sized, S: BuildHasher, A: Allocator {
    fn index(&self, key: &Q) -> &V;
}
```

Stable since 1.0.0.

Returns a reference to the value corresponding to the supplied key.

## Panics

Panics if the key is not present in the `HashMap`.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1500).
