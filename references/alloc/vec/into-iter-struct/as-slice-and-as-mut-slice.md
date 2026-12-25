# `std::vec::IntoIter`: the remaining items with `as_slice` and `as_mut_slice`

## `as_slice`

```rust
pub fn as_slice(&self) -> &[T]
```

`impl<T, A: Allocator> IntoIter<T, A>`. Stable since 1.15.0.

Returns the remaining items of this iterator as a slice.

### Examples

```rust
let vec = vec!['a', 'b', 'c'];
let mut into_iter = vec.into_iter();
assert_eq!(into_iter.as_slice(), &['a', 'b', 'c']);
let _ = into_iter.next().unwrap();
assert_eq!(into_iter.as_slice(), &['b', 'c']);
```

## `as_mut_slice`

```rust
pub fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, A: Allocator> IntoIter<T, A>`. Stable since 1.15.0.

Returns the remaining items of this iterator as a mutable slice.

### Examples

```rust
let vec = vec!['a', 'b', 'c'];
let mut into_iter = vec.into_iter();
assert_eq!(into_iter.as_slice(), &['a', 'b', 'c']);
into_iter.as_mut_slice()[2] = 'z';
assert_eq!(into_iter.next().unwrap(), 'a');
assert_eq!(into_iter.next().unwrap(), 'b');
assert_eq!(into_iter.next().unwrap(), 'z');
```

Source: [`into_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/into_iter.rs#L90).
