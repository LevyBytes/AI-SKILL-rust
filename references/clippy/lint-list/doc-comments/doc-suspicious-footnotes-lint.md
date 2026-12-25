# `clippy::doc_suspicious_footnotes` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.89.0.

Message: looks like a link or footnote ref, but with no definition

## What it does

Detects syntax that looks like a footnote reference.

Rustdoc footnotes are compatible with GitHub-Flavored Markdown (GFM).
GFM does not parse a footnote reference unless its definition also
exists. This lint checks for footnote references with missing
definitions, unless it thinks you're writing a regex.

## Why is this bad?

This probably means that a footnote was meant to exist,
but was not written.

## Example

```rust,no_run
/// This is not a footnote[^1], because no definition exists.
fn my_fn() {}
```

Use instead:

```rust,no_run
/// This is a footnote[^1].
///
/// [^1]: defined here
fn my_fn() {}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L368).
