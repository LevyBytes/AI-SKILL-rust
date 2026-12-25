# `slice`: `starts_with` and `ends_with`

## `starts_with`

```rust
#[must_use]
pub fn starts_with(&self, needle: &[T]) -> bool
where
    T: PartialEq,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns `true` if `needle` is a prefix of the slice or equal to the slice.

### Examples

```rust
let v = [10, 40, 30];
assert!(v.starts_with(&[10]));
assert!(v.starts_with(&[10, 40]));
assert!(v.starts_with(&v));
assert!(!v.starts_with(&[50]));
assert!(!v.starts_with(&[10, 50]));
```

Always returns `true` if `needle` is an empty slice:

```rust
let v = &[10, 40, 30];
assert!(v.starts_with(&[]));
let v: &[u8] = &[];
assert!(v.starts_with(&[]));
```

## `ends_with`

```rust
#[must_use]
pub fn ends_with(&self, needle: &[T]) -> bool
where
    T: PartialEq,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns `true` if `needle` is a suffix of the slice or equal to the slice.

### Examples

```rust
let v = [10, 40, 30];
assert!(v.ends_with(&[30]));
assert!(v.ends_with(&[40, 30]));
assert!(v.ends_with(&v));
assert!(!v.ends_with(&[50]));
assert!(!v.ends_with(&[50, 30]));
```

Always returns `true` if `needle` is an empty slice:

```rust
let v = &[10, 40, 30];
assert!(v.ends_with(&[]));
let v: &[u8] = &[];
assert!(v.ends_with(&[]));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2632).
