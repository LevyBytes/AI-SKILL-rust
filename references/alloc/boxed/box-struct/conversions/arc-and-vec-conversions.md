# `Box`: `From` conversions with `Arc` and `Vec`

## `From<Box<T, A>>` for `Arc<T, A>`

```rust
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Arc<T, A> {
    fn from(v: Box<T, A>) -> Arc<T, A>;
}
```

Stable since 1.21.0.

Move a boxed object to a new, reference-counted allocation.

### Example

```rust
# use std::sync::Arc;
let unique: Box<str> = Box::from("eggplant");
let shared: Arc<str> = Arc::from(unique);
assert_eq!("eggplant", &shared[..]);
```

## `From<Box<[T], A>>` for `Vec<T, A>`

```rust
impl<T, A: Allocator> From<Box<[T], A>> for Vec<T, A> {
    fn from(s: Box<[T], A>) -> Self;
}
```

Stable since 1.18.0.

Converts a boxed slice into a vector by transferring ownership of
the existing heap allocation.

### Examples

```rust
let b: Box<[i32]> = vec![1, 2, 3].into_boxed_slice();
assert_eq!(Vec::from(b), vec![1, 2, 3]);
```

## `From<Vec<T, A>>` for `Box<[T], A>`

```rust
impl<T, A: Allocator> From<Vec<T, A>> for Box<[T], A> {
    fn from(v: Vec<T, A>) -> Self;
}
```

Stable since 1.20.0.

Converts a vector into a boxed slice.

Before doing the conversion, this method discards excess capacity like [`Vec::shrink_to_fit`](../../../vec/vec-struct/capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit).

### Examples

```rust
assert_eq!(Box::from(vec![1, 2, 3]), vec![1, 2, 3].into_boxed_slice());
```

Any excess capacity is removed:

```rust
let mut vec = Vec::with_capacity(10);
vec.extend([1, 2, 3]);

assert_eq!(Box::from(vec), vec![1, 2, 3].into_boxed_slice());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4180), [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
