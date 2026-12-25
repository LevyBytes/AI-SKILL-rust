# `Vec`: `From` conversions with `Arc<[T]>`, `Cow<[T]>` and slices

## `From<Vec<T, A>>` for `Arc<[T], A>`

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Arc<[T], A> {
    fn from(v: Vec<T, A>) -> Arc<[T], A>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and moves `v`'s items into it.

### Example

```rust
# use std::sync::Arc;
let unique: Vec<i32> = vec![1, 2, 3];
let shared: Arc<[i32]> = Arc::from(unique);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<Vec<T>>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone> From<Vec<T>> for Cow<'a, [T]> {
    fn from(v: Vec<T>) -> Cow<'a, [T]>;
}
```

Stable since 1.8.0.

Creates an [`Owned`](../../../cow-enum/cow-enum.md) variant of [`Cow`](../../../cow-enum/cow-enum.md)
from an owned instance of [`Vec`](../vec-struct.md).

This conversion does not allocate or clone the data.

## `From<&'a Vec<T>>` for `Cow<'a, [T]>`

```rust
impl<'a, T: Clone> From<&'a Vec<T>> for Cow<'a, [T]> {
    fn from(v: &'a Vec<T>) -> Cow<'a, [T]>;
}
```

Stable since 1.28.0.

Creates a [`Borrowed`](../../../cow-enum/cow-enum.md) variant of [`Cow`](../../../cow-enum/cow-enum.md)
from a reference to [`Vec`](../vec-struct.md).

This conversion does not allocate or clone the data.

## `From<&[T]>` for `Vec<T>`

```rust
impl<T: Clone> From<&[T]> for Vec<T> {
    fn from(s: &[T]) -> Vec<T>;
}
```

Stable since 1.0.0.

Allocates a `Vec<T>` and fills it by cloning `s`'s items.

### Examples

```rust
assert_eq!(Vec::from(&[1, 2, 3][..]), vec![1, 2, 3]);
```

## `From<&mut [T]>` for `Vec<T>`

```rust
impl<T: Clone> From<&mut [T]> for Vec<T> {
    fn from(s: &mut [T]) -> Vec<T>;
}
```

Stable since 1.19.0.

Allocates a `Vec<T>` and fills it by cloning `s`'s items.

### Examples

```rust
assert_eq!(Vec::from(&mut [1, 2, 3][..]), vec![1, 2, 3]);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4199), [`cow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/cow.rs), [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
