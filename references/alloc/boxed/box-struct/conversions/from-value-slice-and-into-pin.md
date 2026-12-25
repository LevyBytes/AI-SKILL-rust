# `Box`: `From<T>`, `From<&[T]>` and `From<Box<T>>` for `Pin<Box<T>>`

## `From<T>` for `Box<T>`

```rust
impl<T> From<T> for Box<T> {
    fn from(t: T) -> Self;
}
```

Stable since 1.6.0.

Converts a `T` into a `Box<T>`

The conversion allocates on the heap and moves `t`
from the stack into it.

### Examples

```rust
let x = 5;
let boxed = Box::new(5);

assert_eq!(Box::from(x), boxed);
```

## `From<Box<T, A>>` for `Pin<Box<T, A>>`

```rust
impl<T: ?Sized, A> From<Box<T, A>> for Pin<Box<T, A>> where A: StaticAllocator + Allocator {
    fn from(boxed: Box<T, A>) -> Self;
}
```

Stable since 1.33.0.

Converts a `Box<T>` into a `Pin<Box<T>>`. If `T` does not implement [`Unpin`](../../../../core/marker/unpin-trait.md), then
`*boxed` will be pinned in memory and unable to be moved.

This conversion does not allocate on the heap and happens in place.

This is also available via [`Box::into_pin`](../construction/pin-pin-in-and-into-pin.md#into_pin).

Constructing and pinning a `Box` with [`<Pin<Box<T>>>::from(Box::new(x))`](../construction/new-and-try-new.md#new)
can also be written more concisely using [`Box::pin(x)`](../construction/pin-pin-in-and-into-pin.md#pin).
This `From` implementation is useful if you already have a `Box<T>`, or you are
constructing a (pinned) `Box` in a different way than with [`Box::new`](../construction/new-and-try-new.md#new).

## `From<&[T]>` for `Box<[T]>`

```rust
impl<T: Clone> From<&[T]> for Box<[T]> {
    fn from(slice: &[T]) -> Box<[T]>;
}
```

Stable since 1.17.0.

Converts a `&[T]` into a `Box<[T]>`

This conversion allocates on the heap
and performs a copy of `slice` and its contents.

### Examples

```rust
// create a &[u8] which will be used to create a Box<[u8]>
let slice: &[u8] = &[104, 101, 108, 108, 111];
let boxed_slice: Box<[u8]> = Box::from(slice);

println!("{boxed_slice:?}");
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L19).
