# `[T]`: flattening with `concat`, `join` and the deprecated `connect`

## `concat`

```rust
pub fn concat<Item>(&self) -> <[T] as Concat<Item>>::Output
where
    [T]: Concat<Item>,
    Item: ?Sized
```

`impl<T> [T]`. Stable since 1.0.0.

Flattens a slice of `T` into a single value `Self::Output`.

### Examples

```rust
assert_eq!(["hello", "world"].concat(), "helloworld");
assert_eq!([[1, 2], [3, 4]].concat(), [1, 2, 3, 4]);
```

## `join`

```rust
pub fn join<Separator>(
    &self,
    sep: Separator,
) -> <[T] as Join<Separator>>::Output
where
    [T]: Join<Separator>
```

`impl<T> [T]`. Stable since 1.3.0.

Flattens a slice of `T` into a single value `Self::Output`, placing a
given separator between each.

### Examples

```rust
assert_eq!(["hello", "world"].join(" "), "hello world");
assert_eq!([[1, 2], [3, 4]].join(&0), [1, 2, 0, 3, 4]);
assert_eq!([[1, 2], [3, 4]].join(&[0, 0][..]), [1, 2, 0, 0, 3, 4]);
```

## `connect`

```rust
pub fn connect<Separator>(
    &self,
    sep: Separator,
) -> <[T] as Join<Separator>>::Output
where
    [T]: Join<Separator>
```

`impl<T> [T]`. Stable since 1.0.0.

Flattens a slice of `T` into a single value `Self::Output`, placing a
given separator between each.

### Examples

```rust
# #![allow(deprecated)]
assert_eq!(["hello", "world"].connect(" "), "hello world");
assert_eq!([[1, 2], [3, 4]].connect(&0), [1, 2, 0, 3, 4]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L596).
