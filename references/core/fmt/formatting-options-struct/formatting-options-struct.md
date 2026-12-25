# `std::fmt::FormattingOptions` struct

`std::fmt::FormattingOptions`, also `core::fmt::FormattingOptions`.

```rust
pub struct FormattingOptions { /* private fields */ }
```

Nightly-only: `formatting_options`.

Options for formatting.

`FormattingOptions` is a [`Formatter`](../formatter-struct/formatter-struct.md) without an attached [`Write`](../write-trait/write-trait.md) trait.
It is mainly used to construct `Formatter` instances.

## Trait implementations

```rust
impl Copy for FormattingOptions
impl Clone for FormattingOptions
impl Debug for FormattingOptions
impl StructuralPartialEq for FormattingOptions
impl PartialEq for FormattingOptions
impl Eq for FormattingOptions
impl Default for FormattingOptions
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L289).
