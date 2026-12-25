# Off-by-one error for wrapping enum variant doc comments

When using the `wrap_comments` feature, the comments were being wrapped at a column width off-by-one.

**Original:**

```rust,ignore
pub enum Severity {
    /// But here, this comment is 120 columns wide and the formatter wants to split it up onto two separate lines still.
    Error,
    /// This comment is 119 columns wide and works perfectly. Lorem ipsum. lorem ipsum. lorem ipsum. lorem ipsum lorem.
    Warning,
}
```

**Style edition 2021:**

```rust,ignore
pub enum Severity {
    /// But here, this comment is 120 columns wide and the formatter wants to split it up onto two separate lines
    /// still.
    Error,
    /// This comment is 119 columns wide and works perfectly. Lorem ipsum. lorem ipsum. lorem ipsum. lorem ipsum lorem.
    Warning,
}
```

**Style edition 2024:**

```rust,ignore
pub enum Severity {
    /// But here, this comment is 120 columns wide and the formatter wants to split it up onto two separate lines still.
    Error,
    /// This comment is 119 columns wide and works perfectly. Lorem ipsum. lorem ipsum. lorem ipsum. lorem ipsum lorem.
    Warning,
}
```

Source: [`rustfmt-formatting-fixes`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt-formatting-fixes.html#off-by-one-error-for-wrapping-enum-variant-doc-comments).
