# `FormattingOptions`: `width`, `precision` and their getters

## `width`

```rust
pub const fn width(&mut self, width: Option<u16>) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or removes the width.

This is a parameter for the “minimum width” that the format should take
up. If the value’s string does not fill up this many characters, then
the padding specified by [`FormattingOptions::fill`](fill-and-align.md#fill)/[`FormattingOptions::align`](fill-and-align.md#align)
will be used to take up the required space.

## `precision`

```rust
pub const fn precision(&mut self, precision: Option<u16>) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or removes the precision.

- For non-numeric types, this can be considered a “maximum width”. If
  the resulting string is longer than this width, then it is truncated
  down to this many characters and that truncated value is emitted with
  proper fill, alignment and width if those parameters are set.
- For integral types, this is ignored.
- For floating-point types, this indicates how many digits after the
decimal point should be printed.

## `get_width`

```rust
pub const fn get_width(&self) -> Option<u16>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current width.

## `get_precision`

```rust
pub const fn get_precision(&self) -> Option<u16>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current precision.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L428).
