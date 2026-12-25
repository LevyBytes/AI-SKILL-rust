# Traits implemented by `BTreeSet`

## Operator traits

```rust
impl<T: Ord + Clone, A: AllocatorClone> Sub<&BTreeSet<T, A>> for &BTreeSet<T, A>
impl<T: Ord + Clone, A: AllocatorClone> BitXor<&BTreeSet<T, A>> for &BTreeSet<T, A>
impl<T: Ord + Clone, A: AllocatorClone> BitAnd<&BTreeSet<T, A>> for &BTreeSet<T, A>
impl<T: Ord + Clone, A: AllocatorClone> BitOr<&BTreeSet<T, A>> for &BTreeSet<T, A>
```

## Conversion traits

```rust
impl<T: Ord, const N: usize> From<[T; N]> for BTreeSet<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Hash, A: AllocatorClone> Hash for BTreeSet<T, A>
impl<T: PartialEq, A: AllocatorClone> PartialEq for BTreeSet<T, A>
impl<T: Eq, A: AllocatorClone> Eq for BTreeSet<T, A>
impl<T: PartialOrd, A: AllocatorClone> PartialOrd for BTreeSet<T, A>
impl<T: Ord, A: AllocatorClone> Ord for BTreeSet<T, A>
impl<T: Clone, A: AllocatorClone> Clone for BTreeSet<T, A>
impl<T> Default for BTreeSet<T>
```

## Formatting and error traits

```rust
impl<T: Debug, A: AllocatorClone> Debug for BTreeSet<T, A>
```

## Iterator traits

```rust
impl<T: Ord> FromIterator<T> for BTreeSet<T>
impl<T, A: AllocatorClone> IntoIterator for BTreeSet<T, A>
impl<'a, T, A: AllocatorClone> IntoIterator for &'a BTreeSet<T, A>
impl<T: Ord, A: AllocatorClone> Extend<T> for BTreeSet<T, A>
impl<'a, T: 'a + Ord + Copy, A: AllocatorClone> Extend<&'a T> for BTreeSet<T, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L78).
