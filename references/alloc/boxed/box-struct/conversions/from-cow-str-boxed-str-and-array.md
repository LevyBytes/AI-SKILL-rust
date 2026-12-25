# `Box`: `From<Cow<str>>`, `From<Box<str>>` for `Box<[u8]>` and `From<[T; N]>`

## `From<Cow<'_, str>>` for `Box<str>`

```rust
impl From<Cow<'_, str>> for Box<str> {
    fn from(cow: Cow<'_, str>) -> Box<str>;
}
```

Stable since 1.45.0.

Converts a `Cow<'_, str>` into a `Box<str>`

When `cow` is the `Cow::Borrowed` variant, this
conversion allocates on the heap and copies the
underlying `str`. Otherwise, it will try to reuse the owned
`String`'s allocation.

### Examples

```rust
use std::borrow::Cow;

let unboxed = Cow::Borrowed("hello");
let boxed: Box<str> = Box::from(unboxed);
println!("{boxed}");
```

```rust
# use std::borrow::Cow;
let unboxed = Cow::Owned("hello".to_string());
let boxed: Box<str> = Box::from(unboxed);
println!("{boxed}");
```

## `From<Box<str, A>>` for `Box<[u8], A>`

```rust
impl<A: Allocator> From<Box<str, A>> for Box<[u8], A> {
    fn from(s: Box<str, A>) -> Self;
}
```

Stable since 1.19.0.

Converts a `Box<str>` into a `Box<[u8]>`

This conversion does not allocate on the heap and happens in place.

### Examples

```rust
// create a Box<str> which will be used to create a Box<[u8]>
let boxed: Box<str> = Box::from("hello");
let boxed_str: Box<[u8]> = Box::from(boxed);

// create a &[u8] which will be used to create a Box<[u8]>
let slice: &[u8] = &[104, 101, 108, 108, 111];
let boxed_slice = Box::from(slice);

assert_eq!(boxed_slice, boxed_str);
```

## `From<[T; N]>` for `Box<[T]>`

```rust
impl<T, const N: usize> From<[T; N]> for Box<[T]> {
    fn from(array: [T; N]) -> Box<[T]>;
}
```

Stable since 1.45.0.

Converts a `[T; N]` into a `Box<[T]>`

This conversion moves the array to newly heap-allocated memory.

### Examples

```rust
let boxed: Box<[u8]> = Box::from([4, 2]);
println!("{boxed:?}");
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L166).
