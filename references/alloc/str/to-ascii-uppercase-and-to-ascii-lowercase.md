# `str`: ASCII case copies with `to_ascii_uppercase` and `to_ascii_lowercase`

## `to_ascii_uppercase`

```rust
pub fn to_ascii_uppercase(&self) -> String
```

`impl str`. Stable since 1.23.0.

Returns a copy of this string where each character is mapped to its
ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`make_ascii_uppercase`](../../core/primitive-types/str-type/ascii-and-case/make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_uppercase).

To uppercase ASCII characters in addition to non-ASCII characters, use
[`to_uppercase`](to-uppercase.md).

### Examples

```rust
let s = "Grüße, Jürgen ❤";

assert_eq!("GRüßE, JüRGEN ❤", s.to_ascii_uppercase());
```

## `to_ascii_lowercase`

```rust
pub fn to_ascii_lowercase(&self) -> String
```

`impl str`. Stable since 1.23.0.

Returns a copy of this string where each character is mapped to its
ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`make_ascii_lowercase`](../../core/primitive-types/str-type/ascii-and-case/make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_lowercase).

To lowercase ASCII characters in addition to non-ASCII characters, use
[`to_lowercase`](to-lowercase.md).

### Examples

```rust
let s = "Grüße, Jürgen ❤";

assert_eq!("grüße, jürgen ❤", s.to_ascii_lowercase());
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L856).
