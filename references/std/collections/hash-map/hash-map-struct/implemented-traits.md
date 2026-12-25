# Traits implemented by `HashMap`

## Operator traits

```rust
impl<K, Q, V, S, A> Index<&Q> for HashMap<K, V, S, A> where K: Eq + Hash + Borrow<Q>, Q: Eq + Hash + ?Sized, S: BuildHasher, A: Allocator
```

## Conversion traits

```rust
impl<K, V, const N: usize> From<[(K, V); N]> for HashMap<K, V, RandomState> where K: Eq + Hash
```

## Comparison, cloning, hashing and marker traits

```rust
impl<K, V, S, A> Clone for HashMap<K, V, S, A> where K: Clone, V: Clone, S: Clone, A: Allocator + Clone
impl<K, V, S, A> PartialEq for HashMap<K, V, S, A> where K: Eq + Hash, V: PartialEq, S: BuildHasher, A: Allocator
impl<K, V, S, A> Eq for HashMap<K, V, S, A> where K: Eq + Hash, V: Eq, S: BuildHasher, A: Allocator
impl<K, V, S> Default for HashMap<K, V, S> where S: Default
```

## Formatting and error traits

```rust
impl<K, V, S, A> Debug for HashMap<K, V, S, A> where K: Debug, V: Debug, A: Allocator
```

## Iterator traits

```rust
impl<'a, K, V, S, A: Allocator> IntoIterator for &'a HashMap<K, V, S, A>
impl<'a, K, V, S, A: Allocator> IntoIterator for &'a mut HashMap<K, V, S, A>
impl<K, V, S, A: Allocator> IntoIterator for HashMap<K, V, S, A>
impl<K, V, S> FromIterator<(K, V)> for HashMap<K, V, S> where K: Eq + Hash, S: BuildHasher + Default
impl<K, V, S, A> Extend<(K, V)> for HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator
impl<'a, K, V, S, A> Extend<(&'a K, &'a V)> for HashMap<K, V, S, A> where K: Eq + Hash + Copy, V: Copy, S: BuildHasher, A: Allocator
```

## Other traits

```rust
impl<K, V, S> UnwindSafe for HashMap<K, V, S> where K: UnwindSafe, V: UnwindSafe, S: UnwindSafe
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L245).
