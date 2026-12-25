# Traits implemented by `BinaryHeap`

## Conversion traits

```rust
impl<T: Ord, A: AllocatorNightly> From<Vec<T, A>> for BinaryHeap<T, A>
impl<T: Ord, const N: usize> From<[T; N]> for BinaryHeap<T>
impl<T, A: Allocator> From<BinaryHeap<T, A>> for Vec<T, A>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Clone, A: Allocator + Clone> Clone for BinaryHeap<T, A>
impl<T> Default for BinaryHeap<T>
```

## Formatting and error traits

```rust
impl<T: Debug, A: Allocator> Debug for BinaryHeap<T, A>
```

## Iterator traits

```rust
impl<T: Ord> FromIterator<T> for BinaryHeap<T>
impl<T, A: Allocator> IntoIterator for BinaryHeap<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a BinaryHeap<T, A>
impl<T: Ord, A: Allocator> Extend<T> for BinaryHeap<T, A>
impl<'a, T: 'a + Ord + Copy, A: Allocator> Extend<&'a T> for BinaryHeap<T, A>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L274).
