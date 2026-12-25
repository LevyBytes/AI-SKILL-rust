# `str`: `make_ascii_uppercase` and `make_ascii_lowercase`

## `make_ascii_uppercase`

```rust
pub const fn make_ascii_uppercase(&mut self)
```

`impl str`. Stable since 1.23.0; const since 1.84.0.

Converts this string to its ASCII upper case equivalent in-place.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but all other characters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`to_ascii_uppercase()`](../../../../alloc/str/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase).

### Examples

```rust
let mut s = String::from("Grüße, Jürgen ❤");

s.make_ascii_uppercase();

assert_eq!("GRüßE, JüRGEN ❤", s);
```

## `make_ascii_lowercase`

```rust
pub const fn make_ascii_lowercase(&mut self)
```

`impl str`. Stable since 1.23.0; const since 1.84.0.

Converts this string to its ASCII lower case equivalent in-place.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but all other characters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`to_ascii_lowercase()`](../../../../alloc/str/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase).

### Examples

```rust
let mut s = String::from("GRÜßE, JÜRGEN ❤");

s.make_ascii_lowercase();

assert_eq!("grÜße, jÜrgen ❤", s);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2933).
