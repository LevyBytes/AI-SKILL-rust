# Traits implemented by `BTreeMap`

## Operator traits

```rust
impl<K, V, A: AllocatorClone> Drop for BTreeMap<K, V, A>
impl<K, Q, V, A: AllocatorClone> Index<&Q> for BTreeMap<K, V, A> where K: Borrow<Q> + Ord, Q: Ord + ?Sized
```

## Conversion traits

```rust
impl<K: Ord, V, const N: usize> From<[(K, V); N]> for BTreeMap<K, V>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<K: Clone, V: Clone, A: AllocatorClone> Clone for BTreeMap<K, V, A>
impl<K: Hash, V: Hash, A: AllocatorClone> Hash for BTreeMap<K, V, A>
impl<K, V> Default for BTreeMap<K, V>
impl<K: PartialEq, V: PartialEq, A: AllocatorClone> PartialEq for BTreeMap<K, V, A>
impl<K: Eq, V: Eq, A: AllocatorClone> Eq for BTreeMap<K, V, A>
impl<K: PartialOrd, V: PartialOrd, A: AllocatorClone> PartialOrd for BTreeMap<K, V, A>
impl<K: Ord, V: Ord, A: AllocatorClone> Ord for BTreeMap<K, V, A>
```

## Formatting and error traits

```rust
impl<K: Debug, V: Debug, A: AllocatorClone> Debug for BTreeMap<K, V, A>
```

## Iterator traits

```rust
impl<'a, K, V, A: AllocatorClone> IntoIterator for &'a BTreeMap<K, V, A>
impl<'a, K, V, A: AllocatorClone> IntoIterator for &'a mut BTreeMap<K, V, A>
impl<K, V, A: AllocatorClone> IntoIterator for BTreeMap<K, V, A>
impl<K: Ord, V> FromIterator<(K, V)> for BTreeMap<K, V>
impl<K: Ord, V, A: AllocatorClone> Extend<(K, V)> for BTreeMap<K, V, A>
impl<'a, K: Ord + Copy, V: Copy, A: AllocatorClone> Extend<(&'a K, &'a V)> for BTreeMap<K, V, A>
```

## Other traits

```rust
impl<K, V, A> UnwindSafe for BTreeMap<K, V, A> where A: UnwindSafe + AllocatorClone, K: RefUnwindSafe, V: RefUnwindSafe
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L189).
