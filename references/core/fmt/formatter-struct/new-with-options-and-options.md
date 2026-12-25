# `Formatter`: `new`, `with_options` and `options`

## `new`

```rust
pub const fn new(write: &'a mut (dyn Write + 'a), options: FormattingOptions) -> Self
```

`impl<'a> Formatter<'a>`. Nightly-only: `formatting_options`.

Creates a new formatter with given [`FormattingOptions`](../formatting-options-struct/formatting-options-struct.md).

If `write` is a reference to a formatter, it is recommended to use
[`Formatter::with_options`](#with_options) instead as this can borrow the underlying
`write`, thereby bypassing one layer of indirection.

You may alternatively use [`FormattingOptions::create_formatter()`](../formatting-options-struct/create-formatter.md).

## `with_options`

```rust
pub const fn with_options<'b>(&'b mut self, options: FormattingOptions) -> Formatter<'b>
```

`impl<'a> Formatter<'a>`. Nightly-only: `formatting_options`.

Creates a new formatter based on this one with given [`FormattingOptions`](../formatting-options-struct/formatting-options-struct.md).

## `options`

```rust
pub const fn options(&self) -> FormattingOptions
```

`impl<'a> Formatter<'a>`. Nightly-only: `formatting_options`.

Returns the formatting options this formatter corresponds to.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L576).
