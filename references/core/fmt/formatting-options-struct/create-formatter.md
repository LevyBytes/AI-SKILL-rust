# `FormattingOptions`: `create_formatter`

```rust
pub const fn create_formatter<'a>(self, write: &'a mut (dyn Write + 'a)) -> Formatter<'a>
```

`impl FormattingOptions`. Nightly-only: `formatting_options`.

Creates a [`Formatter`](../formatter-struct/formatter-struct.md) that writes its output to the given [`Write`](../write-trait/write-trait.md) trait.

You may alternatively use [`Formatter::new()`](../formatter-struct/new-with-options-and-options.md#new).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L535).
