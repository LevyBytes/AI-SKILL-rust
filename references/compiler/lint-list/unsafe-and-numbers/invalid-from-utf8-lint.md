# `invalid_from_utf8` lint (warn by default)

The `invalid_from_utf8` lint checks for calls to
`std::str::from_utf8` and `std::str::from_utf8_mut`
with a known invalid UTF-8 value.

## Example

```rust
# #[allow(unused)]
std::str::from_utf8(b"Ru\x82st");
```

This will produce:

```text
warning: calls to `std::str::from_utf8` with an invalid literal always return an error
 --> lint_example.rs:3:1
  |
3 | std::str::from_utf8(b"Ru\x82st");
  | ^^^^^^^^^^^^^^^^^^^^-----------^
  |                     |
  |                     the literal was valid UTF-8 up to the 2 bytes
  |
  = note: `#[warn(invalid_from_utf8)]` on by default
```

## Explanation

Trying to create such a `str` would always return an error as per documentation
for `std::str::from_utf8` and `std::str::from_utf8_mut`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#invalid-from-utf8).
