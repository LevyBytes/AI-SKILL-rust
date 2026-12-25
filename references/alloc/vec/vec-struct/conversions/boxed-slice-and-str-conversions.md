# `Vec`: `From` conversions with `Box<[T]>` and `&str`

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

Before doing the conversion, this method discards excess capacity like [`Vec::shrink_to_fit`](../capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit).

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

## `From<&str>` for `Vec<u8>`

```rust
impl From<&str> for Vec<u8> {
    fn from(s: &str) -> Vec<u8>;
}
```

Stable since 1.0.0.

Allocates a `Vec<u8>` and fills it with a UTF-8 string.

### Examples

```rust
assert_eq!(Vec::from("123"), vec![b'1', b'2', b'3']);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L4479).
