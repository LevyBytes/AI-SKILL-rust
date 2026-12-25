# `Box`: `From<&mut [T]>`, `From<Cow<[T]>>`, `From<&str>` and `From<&mut str>`

## `From<&mut [T]>` for `Box<[T]>`

```rust
impl<T: Clone> From<&mut [T]> for Box<[T]> {
    fn from(slice: &mut [T]) -> Box<[T]>;
}
```

Stable since 1.84.0.

Converts a `&mut [T]` into a `Box<[T]>`

This conversion allocates on the heap
and performs a copy of `slice` and its contents.

### Examples

```rust
// create a &mut [u8] which will be used to create a Box<[u8]>
let mut array = [104, 101, 108, 108, 111];
let slice: &mut [u8] = &mut array;
let boxed_slice: Box<[u8]> = Box::from(slice);

println!("{boxed_slice:?}");
```

## `From<Cow<'_, [T]>>` for `Box<[T]>`

```rust
impl<T: Clone> From<Cow<'_, [T]>> for Box<[T]> {
    fn from(cow: Cow<'_, [T]>) -> Box<[T]>;
}
```

Stable since 1.45.0.

Converts a `Cow<'_, [T]>` into a `Box<[T]>`

When `cow` is the `Cow::Borrowed` variant, this
conversion allocates on the heap and copies the
underlying slice. Otherwise, it will try to reuse the owned
`Vec`'s allocation.

## `From<&str>` for `Box<str>`

```rust
impl From<&str> for Box<str> {
    fn from(s: &str) -> Box<str>;
}
```

Stable since 1.17.0.

Converts a `&str` into a `Box<str>`

This conversion allocates on the heap
and performs a copy of `s`.

### Examples

```rust
let boxed: Box<str> = Box::from("hello");
println!("{boxed}");
```

## `From<&mut str>` for `Box<str>`

```rust
impl From<&mut str> for Box<str> {
    fn from(s: &mut str) -> Box<str>;
}
```

Stable since 1.84.0.

Converts a `&mut str` into a `Box<str>`

This conversion allocates on the heap
and performs a copy of `s`.

### Examples

```rust
let mut original = String::from("hello");
let original: &mut str = &mut original;
let boxed: Box<str> = Box::from(original);
println!("{boxed}");
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L83).
