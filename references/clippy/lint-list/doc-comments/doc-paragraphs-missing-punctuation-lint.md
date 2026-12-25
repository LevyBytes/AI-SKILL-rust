# `clippy::doc_paragraphs_missing_punctuation` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.93.0.

Message: missing terminal punctuation in doc comments

## What it does

Checks for doc comments whose paragraphs do not end with a period or another punctuation mark.
Various Markdowns constructs are taken into account to avoid false positives.

## Why is this bad?

A project may wish to enforce consistent doc comments by making sure paragraphs end with a
punctuation mark.

## Example

```rust,no_run
/// Returns a random number
///
/// It was chosen by a fair dice roll
# fn foo() {}
```

Use instead:

```rust,no_run
/// Returns a random number.
///
/// It was chosen by a fair dice roll.
# fn foo() {}
```

## Terminal punctuation marks

This lint treats these characters as end markers: '.', '?', '!', '…' and ':'.

The colon is not exactly a terminal punctuation mark, but this is required for paragraphs that
introduce a table or a list for example.

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L333).
