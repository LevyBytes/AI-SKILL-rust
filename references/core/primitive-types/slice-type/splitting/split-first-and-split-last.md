# `slice`: `split_first`, `split_last` and their `_mut` forms

## `split_first`

```rust
#[must_use]
pub const fn split_first(&self) -> Option<(&T, &[T])>
```

`impl<T> [T]`. Stable since 1.5.0; const since 1.56.0.

Returns the first and all the rest of the elements of the slice, or `None` if it is empty.

### Examples

```rust
let x = &[0, 1, 2];

if let Some((first, elements)) = x.split_first() {
    assert_eq!(first, &0);
    assert_eq!(elements, &[1, 2]);
}
```

## `split_first_mut`

```rust
#[must_use]
pub const fn split_first_mut(&mut self) -> Option<(&mut T, &mut [T])>
```

`impl<T> [T]`. Stable since 1.5.0; const since 1.83.0.

Returns the first and all the rest of the elements of the slice, or `None` if it is empty.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some((first, elements)) = x.split_first_mut() {
    *first = 3;
    elements[0] = 4;
    elements[1] = 5;
}
assert_eq!(x, &[3, 4, 5]);
```

## `split_last`

```rust
#[must_use]
pub const fn split_last(&self) -> Option<(&T, &[T])>
```

`impl<T> [T]`. Stable since 1.5.0; const since 1.56.0.

Returns the last and all the rest of the elements of the slice, or `None` if it is empty.

### Examples

```rust
let x = &[0, 1, 2];

if let Some((last, elements)) = x.split_last() {
    assert_eq!(last, &2);
    assert_eq!(elements, &[0, 1]);
}
```

## `split_last_mut`

```rust
#[must_use]
pub const fn split_last_mut(&mut self) -> Option<(&mut T, &mut [T])>
```

`impl<T> [T]`. Stable since 1.5.0; const since 1.83.0.

Returns the last and all the rest of the elements of the slice, or `None` if it is empty.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some((last, elements)) = x.split_last_mut() {
    *last = 3;
    elements[0] = 4;
    elements[1] = 5;
}
assert_eq!(x, &[4, 5, 3]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L200).
