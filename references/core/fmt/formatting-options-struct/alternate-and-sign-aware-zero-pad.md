# `FormattingOptions`: `alternate`, `sign_aware_zero_pad` and their getters

## `sign_aware_zero_pad`

```rust
pub const fn sign_aware_zero_pad(&mut self, sign_aware_zero_pad: bool) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or unsets the `0` flag.

This is used to indicate for integer formats that the padding to width should both be done with a 0 character as well as be sign-aware

## `alternate`

```rust
pub const fn alternate(&mut self, alternate: bool) -> &mut Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Sets or unsets the `#` flag.

This flag indicates that the "alternate" form of printing should be
used. The alternate forms are:

- [`Debug`](../debug-trait/debug-trait.md) : pretty-print the [`Debug`](../debug-trait/debug-trait.md) formatting (adds linebreaks and indentation)
- [`LowerHex`](../lower-hex-trait.md) as well as [`UpperHex`](../upper-hex-trait.md) - precedes the argument with a `0x`
- [`Octal`](../octal-trait.md) - precedes the argument with a `0o`
- [`Binary`](../binary-trait.md) - precedes the argument with a `0b`

## `get_sign_aware_zero_pad`

```rust
pub const fn get_sign_aware_zero_pad(&self) -> bool
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current `0` flag.

## `get_alternate`

```rust
pub const fn get_alternate(&self) -> bool
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Returns the current `#` flag.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L370).
