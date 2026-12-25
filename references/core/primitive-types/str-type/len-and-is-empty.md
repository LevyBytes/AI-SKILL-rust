# `str`: `len` and `is_empty`

## `len`

```rust
#[must_use]
pub const fn len(&self) -> usize
```

`impl str`. Stable since 1.0.0; const since 1.39.0.

Returns the length of `self`.

This length is in bytes, not [`char`](../char-type/char-type.md)s or graphemes. In other words,
it might not be what a human considers the length of the string.

### Examples

```rust
let len = "foo".len();
assert_eq!(3, len);

assert_eq!("ƒoo".len(), 4); // fancy f!
assert_eq!("ƒoo".chars().count(), 3);
```

## `is_empty`

```rust
#[must_use]
pub const fn is_empty(&self) -> bool
```

`impl str`. Stable since 1.0.0; const since 1.39.0.

Returns `true` if `self` has a length of zero bytes.

### Examples

```rust
let s = "";
assert!(s.is_empty());

let s = "not empty";
assert!(!s.is_empty());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L155).
