# `Cow`: `From<String>`, `From<&String>` and `From<&[T]>`, and into `Arc`

## `From<String>` for `Cow<'a, str>`

```rust
impl<'a> From<String> for Cow<'a, str> {
    fn from(s: String) -> Cow<'a, str>;
}
```

Stable since 1.0.0.

Converts a [`String`](../string/string-struct/string-struct.md) into an [`Owned`](cow-enum.md) variant.
No heap allocation is performed, and the string
is not copied.

### Example

```rust
# use std::borrow::Cow;
let s = "eggplant".to_string();
let s2 = "eggplant".to_string();
assert_eq!(Cow::from(s), Cow::<'static, str>::Owned(s2));
```

## `From<&'a String>` for `Cow<'a, str>`

```rust
impl<'a> From<&'a String> for Cow<'a, str> {
    fn from(s: &'a String) -> Cow<'a, str>;
}
```

Stable since 1.28.0.

Converts a [`String`](../string/string-struct/string-struct.md) reference into a [`Borrowed`](cow-enum.md) variant.
No heap allocation is performed, and the string
is not copied.

### Example

```rust
# use std::borrow::Cow;
let s = "eggplant".to_string();
assert_eq!(Cow::from(&s), Cow::Borrowed("eggplant"));
```

## `From<Cow<'a, B>>` for `Arc<B>`

```rust
impl<'a, B> From<Cow<'a, B>> for Arc<B> where B: ToOwned + ?Sized, Arc<B>: From<&'a B> + From<B::Owned> {
    fn from(cow: Cow<'a, B>) -> Arc<B>;
}
```

Stable since 1.45.0.

Creates an atomically reference-counted pointer from a clone-on-write
pointer by copying its content.

### Example

```rust
# use std::sync::Arc;
# use std::borrow::Cow;
let cow: Cow<'_, str> = Cow::Borrowed("eggplant");
let shared: Arc<str> = Arc::from(cow);
assert_eq!("eggplant", &shared[..]);
```

## `From<&'a [T]>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone> From<&'a [T]> for Cow<'a, [T]> {
    fn from(s: &'a [T]) -> Cow<'a, [T]>;
}
```

Stable since 1.8.0.

Creates a [`Borrowed`](cow-enum.md) variant of [`Cow`](cow-enum.md)
from a slice.

This conversion does not allocate or clone the data.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3304), [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs), [`cow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/cow.rs).
