# `char`: `to_ascii_uppercase` and `to_ascii_lowercase`

## `to_ascii_uppercase`

```rust
#[must_use = "to uppercase the value in-place, use `make_ascii_uppercase()`"]
pub const fn to_ascii_uppercase(&self) -> char
```

`impl char`. Stable since 1.23.0; const since 1.52.0.

Makes a copy of the value in its ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`make_ascii_uppercase()`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_uppercase).

To uppercase ASCII characters in addition to non-ASCII characters, use
[`to_uppercase()`](../letter-case/to-uppercase.md).

### Examples

```rust
let ascii = 'a';
let non_ascii = '❤';

assert_eq!('A', ascii.to_ascii_uppercase());
assert_eq!('❤', non_ascii.to_ascii_uppercase());
```

## `to_ascii_lowercase`

```rust
#[must_use = "to lowercase the value in-place, use `make_ascii_lowercase()`"]
pub const fn to_ascii_lowercase(&self) -> char
```

`impl char`. Stable since 1.23.0; const since 1.52.0.

Makes a copy of the value in its ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`make_ascii_lowercase()`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_lowercase).

To lowercase ASCII characters in addition to non-ASCII characters, use
[`to_lowercase()`](../letter-case/to-lowercase.md).

### Examples

```rust
let ascii = 'A';
let non_ascii = '❤';

assert_eq!('a', ascii.to_ascii_lowercase());
assert_eq!('❤', non_ascii.to_ascii_lowercase());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1928).
