# `slice`: `split_off_first`, `split_off_last` and their `_mut` forms

## `split_off_first`

```rust
pub fn split_off_first<'a>(self: &mut &'a Self) -> Option<&'a T>
```

`impl<T> [T]`. Stable since 1.87.0; const is nightly-only: `const_split_off_first_last`.

Removes the first element of the slice and returns a reference
to it.

Returns `None` if the slice is empty.

### Examples

```rust
let mut slice: &[_] = &['a', 'b', 'c'];
let first = slice.split_off_first().unwrap();

assert_eq!(slice, &['b', 'c']);
assert_eq!(first, &'a');
```

## `split_off_first_mut`

```rust
pub fn split_off_first_mut<'a>(self: &mut &'a mut Self) -> Option<&'a mut T>
```

`impl<T> [T]`. Stable since 1.87.0; const is nightly-only: `const_split_off_first_last`.

Removes the first element of the slice and returns a mutable
reference to it.

Returns `None` if the slice is empty.

### Examples

```rust
let mut slice: &mut [_] = &mut ['a', 'b', 'c'];
let first = slice.split_off_first_mut().unwrap();
*first = 'd';

assert_eq!(slice, &['b', 'c']);
assert_eq!(first, &'d');
```

## `split_off_last`

```rust
pub fn split_off_last<'a>(self: &mut &'a Self) -> Option<&'a T>
```

`impl<T> [T]`. Stable since 1.87.0; const is nightly-only: `const_split_off_first_last`.

Removes the last element of the slice and returns a reference
to it.

Returns `None` if the slice is empty.

### Examples

```rust
let mut slice: &[_] = &['a', 'b', 'c'];
let last = slice.split_off_last().unwrap();

assert_eq!(slice, &['a', 'b']);
assert_eq!(last, &'c');
```

## `split_off_last_mut`

```rust
pub fn split_off_last_mut<'a>(self: &mut &'a mut Self) -> Option<&'a mut T>
```

`impl<T> [T]`. Stable since 1.87.0; const is nightly-only: `const_split_off_first_last`.

Removes the last element of the slice and returns a mutable
reference to it.

Returns `None` if the slice is empty.

### Examples

```rust
let mut slice: &mut [_] = &mut ['a', 'b', 'c'];
let last = slice.split_off_last_mut().unwrap();
*last = 'd';

assert_eq!(slice, &['a', 'b']);
assert_eq!(last, &'d');
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5030).
