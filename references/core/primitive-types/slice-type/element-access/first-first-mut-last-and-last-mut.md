# `slice`: `first`, `first_mut`, `last` and `last_mut`

## `first`

```rust
#[must_use]
pub const fn first(&self) -> Option<&T>
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.56.0.

Returns the first element of the slice, or `None` if it is empty.

### Examples

```rust
let v = [10, 40, 30];
assert_eq!(Some(&10), v.first());

let w: &[i32] = &[];
assert_eq!(None, w.first());
```

## `first_mut`

```rust
#[must_use]
pub const fn first_mut(&mut self) -> Option<&mut T>
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.83.0.

Returns a mutable reference to the first element of the slice, or `None` if it is empty.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some(first) = x.first_mut() {
    *first = 5;
}
assert_eq!(x, &[5, 1, 2]);

let y: &mut [i32] = &mut [];
assert_eq!(None, y.first_mut());
```

## `last`

```rust
#[must_use]
pub const fn last(&self) -> Option<&T>
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.56.0.

Returns the last element of the slice, or `None` if it is empty.

### Examples

```rust
let v = [10, 40, 30];
assert_eq!(Some(&30), v.last());

let w: &[i32] = &[];
assert_eq!(None, w.last());
```

## `last_mut`

```rust
#[must_use]
pub const fn last_mut(&mut self) -> Option<&mut T>
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.83.0.

Returns a mutable reference to the last item in the slice, or `None` if it is empty.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some(last) = x.last_mut() {
    *last = 10;
}
assert_eq!(x, &[0, 1, 10]);

let y: &mut [i32] = &mut [];
assert_eq!(None, y.last_mut());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L157).
