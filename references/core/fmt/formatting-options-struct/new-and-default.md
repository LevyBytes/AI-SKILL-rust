# `FormattingOptions`: `new` and `Default`

## `new`

```rust
pub const fn new() -> Self
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Construct a new `FormattingOptions` representing the plain `{}` formatting specifier:

- no flags,
- filled with spaces,
- no alignment,
- no width,
- no precision, and
- no [`DebugAsHex`](debug-as-hex-and-get-debug-as-hex.md) output mode.

## `Default` for `FormattingOptions`

```rust
impl Default for FormattingOptions {
    fn default() -> Self;
}
```

Nightly-only: `formatting_options`.

Same as [`FormattingOptions::new()`](#new).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L344).
