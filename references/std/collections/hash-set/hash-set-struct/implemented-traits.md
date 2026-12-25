# Traits implemented by `HashSet`

## Operator traits

```rust
impl<T, S> BitOr<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default
impl<T, S> BitAnd<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default
impl<T, S> BitXor<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default
impl<T, S> Sub<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default
```

## Conversion traits

```rust
impl<T, const N: usize> From<[T; N]> for HashSet<T, RandomState> where T: Eq + Hash
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T, S, A> Clone for HashSet<T, S, A> where T: Clone, S: Clone, A: Allocator + Clone
impl<T, S, A> PartialEq for HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S, A> Eq for HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<T, S> Default for HashSet<T, S> where S: Default
```

## Formatting and error traits

```rust
impl<T, S, A> Debug for HashSet<T, S, A> where T: Debug, A: Allocator
```

## Iterator traits

```rust
impl<T, S> FromIterator<T> for HashSet<T, S> where T: Eq + Hash, S: BuildHasher + Default
impl<T, S, A> Extend<T> for HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator
impl<'a, T, S, A> Extend<&'a T> for HashSet<T, S, A> where T: 'a + Eq + Hash + Copy, S: BuildHasher, A: Allocator
impl<'a, T, S, A: Allocator> IntoIterator for &'a HashSet<T, S, A>
impl<T, S, A: Allocator> IntoIterator for HashSet<T, S, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L126).
