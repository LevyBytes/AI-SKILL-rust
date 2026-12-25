# `Cow`: `From<&[T; N]>`, `From<Vec<T>>` and `From<&Vec<T>>`, and into `Vec`

## `From<&'a [T; N]>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone, const N: usize> From<&'a [T; N]> for Cow<'a, [T]> {
    fn from(s: &'a [T; N]) -> Cow<'a, [T]>;
}
```

Stable since 1.77.0.

Creates a [`Borrowed`](cow-enum.md) variant of [`Cow`](cow-enum.md)
from a reference to an array.

This conversion does not allocate or clone the data.

## `From<Vec<T>>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone> From<Vec<T>> for Cow<'a, [T]> {
    fn from(v: Vec<T>) -> Cow<'a, [T]>;
}
```

Stable since 1.8.0.

Creates an [`Owned`](cow-enum.md) variant of [`Cow`](cow-enum.md)
from an owned instance of [`Vec`](../vec/vec-struct/vec-struct.md).

This conversion does not allocate or clone the data.

## `From<&'a Vec<T>>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone> From<&'a Vec<T>> for Cow<'a, [T]> {
    fn from(v: &'a Vec<T>) -> Cow<'a, [T]>;
}
```

Stable since 1.28.0.

Creates a [`Borrowed`](cow-enum.md) variant of [`Cow`](cow-enum.md)
from a reference to [`Vec`](../vec/vec-struct/vec-struct.md).

This conversion does not allocate or clone the data.

## `From<Cow<'a, [T]>>` for `Vec<T>`

```rust
impl<'a, T> From<Cow<'a, [T]>> for Vec<T> where [T]: ToOwned<Owned = Vec<T>> {
    fn from(s: Cow<'a, [T]>) -> Vec<T>;
}
```

Stable since 1.14.0.

Converts a clone-on-write slice into a vector.

If `s` already owns a `Vec<T>`, it will be returned directly.
If `s` is borrowing a slice, a new `Vec<T>` will be allocated and
filled by cloning `s`'s items into it.

### Examples

```rust
# use std::borrow::Cow;
let o: Cow<'_, [i32]> = Cow::Owned(vec![1, 2, 3]);
let b: Cow<'_, [i32]> = Cow::Borrowed(&[1, 2, 3]);
assert_eq!(Vec::from(o), Vec::from(b));
```

Source: [`cow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/cow.rs#L18), [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
