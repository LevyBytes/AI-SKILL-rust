# `FormattingOptions`: `sign` and `get_sign`

## `sign`

```rust
pub const fn sign(&mut self, sign: Option<Sign>) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or removes the sign (the `+` or the `-` flag).

- `+`: This is intended for numeric types and indicates that the sign
  should always be printed. By default only the negative sign of signed
  values is printed, and the sign of positive or unsigned values is
  omitted. This flag indicates that the correct sign (+ or -) should
  always be printed.
- `-`: Currently not used

## `get_sign`

```rust
pub const fn get_sign(&self) -> Option<Sign>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current sign (the `+` or the `-` flag).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L357).
