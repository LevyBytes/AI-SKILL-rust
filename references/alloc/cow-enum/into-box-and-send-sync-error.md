# `Cow`: `From` into `Box<[T]>`, `Box<str>` and `Box<dyn Error + Send + Sync>`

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

## `From<Cow<'b, str>>` for `Box<dyn Error + Send + Sync + 'a>`

```rust
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + Send + Sync + 'a> {
    fn from(err: Cow<'b, str>) -> Box<dyn Error + Send + Sync + 'a>;
}
```

Stable since 1.22.0.

Converts a [`Cow`](cow-enum.md) into a box of dyn [`Error`](../../core/error/error-trait/error-trait.md) + [`Send`](../../core/marker/send-trait.md) + [`Sync`](../../core/marker/sync-trait.md).

### Examples

```rust
use std::error::Error;
use std::borrow::Cow;

let a_cow_str_error = Cow::from("a str error");
let a_boxed_error = Box::<dyn Error + Send + Sync>::from(a_cow_str_error);
assert!(
    size_of::<Box<dyn Error + Send + Sync>>() == size_of_val(&a_boxed_error))
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs#L106).
