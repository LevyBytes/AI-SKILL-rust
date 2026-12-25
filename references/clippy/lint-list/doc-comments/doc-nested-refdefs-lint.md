# `clippy::doc_nested_refdefs` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.85.0.

Message: link reference defined in list item or quote

## What it does

Warns if a link reference definition appears at the start of a
list item or quote.

## Why is this bad?

This is probably intended as an intra-doc link. If it is really
supposed to be a reference definition, it can be written outside
of the list item or quote.

## Example

```rust,no_run
//! - [link]: description
```

Use instead:

```rust,no_run
//! - [link][]: description (for intra-doc link)
//!
//! [link]: destination (for link reference definition)
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L274).
