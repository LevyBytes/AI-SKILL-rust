# `String`: length in bytes with `len` and `is_empty`

## `len`

```rust
#[must_use]
pub const fn len(&self) -> usize
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Returns the length of this `String`, in bytes, not [`char`](../../../core/primitive-types/char-type/char-type.md)s or
graphemes. In other words, it might not be what a human considers the
length of the string.

### Examples

```rust
let a = String::from("foo");
assert_eq!(a.len(), 3);

let fancy_f = String::from("ƒoo");
assert_eq!(fancy_f.len(), 4);
assert_eq!(fancy_f.chars().count(), 3);
```

## `is_empty`

```rust
#[must_use]
pub const fn is_empty(&self) -> bool
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Returns `true` if this `String` has a length of zero, and `false` otherwise.

### Examples

```rust
let mut v = String::new();
assert!(v.is_empty());

v.push('a');
assert!(!v.is_empty());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1906).
