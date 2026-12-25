# `invalid_from_utf8_unchecked` lint (deny by default)

The `invalid_from_utf8_unchecked` lint checks for calls to
`std::str::from_utf8_unchecked` and `std::str::from_utf8_unchecked_mut`
with a known invalid UTF-8 value.

## Example

```rust,compile_fail
# #[allow(unused)]
unsafe {
    std::str::from_utf8_unchecked(b"Ru\x82st");
}
```

This will produce:

```text
error: calls to `std::str::from_utf8_unchecked` with an invalid literal are undefined behavior
 --> lint_example.rs:4:5
  |
4 |     std::str::from_utf8_unchecked(b"Ru\x82st");
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^-----------^
  |                                   |
  |                                   the literal was valid UTF-8 up to the 2 bytes
  |
  = note: `#[deny(invalid_from_utf8_unchecked)]` on by default
```

## Explanation

Creating such a `str` would result in undefined behavior as per documentation
for `std::str::from_utf8_unchecked` and `std::str::from_utf8_unchecked_mut`.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#invalid-from-utf8-unchecked).
