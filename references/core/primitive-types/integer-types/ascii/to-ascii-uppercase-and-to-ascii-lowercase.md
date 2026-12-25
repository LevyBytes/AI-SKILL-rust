# `u8`: a copy in the other case with `to_ascii_uppercase` and `to_ascii_lowercase`

## `to_ascii_uppercase`

```rust
#[must_use = "to uppercase the value in-place, use `make_ascii_uppercase()`"]
pub const fn to_ascii_uppercase(&self) -> u8
```

`impl u8`. Stable since 1.23.0; const since 1.52.0.

Makes a copy of the value in its ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`make_ascii_uppercase`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_uppercase).

### Examples

```rust
let lowercase_a = 97u8;

assert_eq!(65, lowercase_a.to_ascii_uppercase());
```

## `to_ascii_lowercase`

```rust
#[must_use = "to lowercase the value in-place, use `make_ascii_lowercase()`"]
pub const fn to_ascii_lowercase(&self) -> u8
```

`impl u8`. Stable since 1.23.0; const since 1.52.0.

Makes a copy of the value in its ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`make_ascii_lowercase`](make-ascii-uppercase-and-make-ascii-lowercase.md#make_ascii_lowercase).

### Examples

```rust
let uppercase_a = 65u8;

assert_eq!(97, uppercase_a.to_ascii_lowercase());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L688).
