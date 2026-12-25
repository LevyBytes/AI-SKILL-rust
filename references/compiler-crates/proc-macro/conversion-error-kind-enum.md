# `proc_macro::ConversionErrorKind` enum

```rust
#[non_exhaustive]
pub enum ConversionErrorKind {
    FailedToUnescape(EscapeError),
    InvalidLiteralKind,
}
```

`proc_macro::ConversionErrorKind`. Nightly-only: `proc_macro_value`.

Errors returned when trying to retrieve a literal unescaped value.

## Variants

- **`FailedToUnescape`**: The literal failed to be escaped, take a look at [`EscapeError`](escape-error-enum.md) for more information.
- **`InvalidLiteralKind`**: Trying to convert a literal with the wrong type.

## Trait implementations

```rust
impl Debug for ConversionErrorKind
impl StructuralPartialEq for ConversionErrorKind
impl PartialEq for ConversionErrorKind
impl Eq for ConversionErrorKind
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L201).
