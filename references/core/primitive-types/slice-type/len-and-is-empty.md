# `slice`: `len` and `is_empty`

## `len`

```rust
#[must_use]
pub const fn len(&self) -> usize
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.39.0.

Returns the number of elements in the slice.

### Examples

```rust
let a = [1, 2, 3];
assert_eq!(a.len(), 3);
```

## `is_empty`

```rust
#[must_use]
pub const fn is_empty(&self) -> bool
```

`impl<T> [T]`. Stable since 1.0.0; const since 1.39.0.

Returns `true` if the slice has a length of 0.

### Examples

```rust
let a = [1, 2, 3];
assert!(!a.is_empty());

let b: &[i32] = &[];
assert!(b.is_empty());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L118).
