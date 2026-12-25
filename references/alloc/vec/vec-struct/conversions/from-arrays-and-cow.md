# `Vec`: `From` arrays and `Cow<[T]>`

## `From<&[T; N]>` for `Vec<T>`

```rust
impl<T: Clone, const N: usize> From<&[T; N]> for Vec<T> {
    fn from(s: &[T; N]) -> Vec<T>;
}
```

Stable since 1.74.0.

Allocates a `Vec<T>` and fills it by cloning `s`'s items.

### Examples

```rust
assert_eq!(Vec::from(&[1, 2, 3]), vec![1, 2, 3]);
```

## `From<&mut [T; N]>` for `Vec<T>`

```rust
impl<T: Clone, const N: usize> From<&mut [T; N]> for Vec<T> {
    fn from(s: &mut [T; N]) -> Vec<T>;
}
```

Stable since 1.74.0.

Allocates a `Vec<T>` and fills it by cloning `s`'s items.

### Examples

```rust
assert_eq!(Vec::from(&mut [1, 2, 3]), vec![1, 2, 3]);
```

## `From<[T; N]>` for `Vec<T>`

```rust
impl<T, const N: usize> From<[T; N]> for Vec<T> {
    fn from(s: [T; N]) -> Vec<T>;
}
```

Stable since 1.44.0.

Allocates a `Vec<T>` and moves `s`'s items into it.

### Examples

```rust
assert_eq!(Vec::from([1, 2, 3]), vec![1, 2, 3]);
```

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

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L4410).
