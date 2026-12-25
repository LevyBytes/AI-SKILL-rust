# `u8`: changing case in place with `make_ascii_uppercase` and `make_ascii_lowercase`

## `make_ascii_uppercase`

```rust
pub const fn make_ascii_uppercase(&mut self)
```

`impl u8`. Stable since 1.23.0; const since 1.84.0.

Converts this value to its ASCII upper case equivalent in-place.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`to_ascii_uppercase`](to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase).

### Examples

```rust
let mut byte = b'a';

byte.make_ascii_uppercase();

assert_eq!(b'A', byte);
```

## `make_ascii_lowercase`

```rust
pub const fn make_ascii_lowercase(&mut self)
```

`impl u8`. Stable since 1.23.0; const since 1.84.0.

Converts this value to its ASCII lower case equivalent in-place.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase).

### Examples

```rust
let mut byte = b'A';

byte.make_ascii_lowercase();

assert_eq!(b'a', byte);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L766).
