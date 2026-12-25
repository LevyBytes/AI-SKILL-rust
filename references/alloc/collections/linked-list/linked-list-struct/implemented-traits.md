# Traits implemented by `LinkedList`

## Operator traits

```rust
impl<T, A: Allocator> Drop for LinkedList<T, A>
```

## Conversion traits

```rust
impl<T, const N: usize> From<[T; N]> for LinkedList<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T> Default for LinkedList<T>
impl<T: PartialEq, A: Allocator> PartialEq for LinkedList<T, A>
impl<T: Eq, A: Allocator> Eq for LinkedList<T, A>
impl<T: PartialOrd, A: Allocator> PartialOrd for LinkedList<T, A>
impl<T: Ord, A: Allocator> Ord for LinkedList<T, A>
impl<T: Clone, A: Allocator + Clone> Clone for LinkedList<T, A>
impl<T: Hash, A: Allocator> Hash for LinkedList<T, A>
impl<T: Send, A: Allocator + Send> Send for LinkedList<T, A>
impl<T: Sync, A: Allocator + Sync> Sync for LinkedList<T, A>
```

## Formatting and error traits

```rust
impl<T: Debug, A: Allocator> Debug for LinkedList<T, A>
```

## Iterator traits

```rust
impl<T> FromIterator<T> for LinkedList<T>
impl<T, A: Allocator> IntoIterator for LinkedList<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a LinkedList<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a mut LinkedList<T, A>
impl<T, A: Allocator> Extend<T> for LinkedList<T, A>
impl<'a, T: 'a + Copy, A: Allocator> Extend<&'a T> for LinkedList<T, A>
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L51).
