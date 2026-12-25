# `clippy::doc_overindented_list_items` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.86.0.

Message: ensure list items are not overindented

## What it does

Detects overindented list items in doc comments where the continuation
lines are indented more than necessary.

## Why is this bad?

Overindented list items in doc comments can lead to inconsistent and
poorly formatted documentation when rendered. Excessive indentation may
cause the text to be misinterpreted as a nested list item or code block,
affecting readability and the overall structure of the documentation.

## Example

```rust,no_run
/// - This is the first item in a list
///      and this line is overindented.
# fn foo() {}
```

Fixes this into:

```rust,no_run
/// - This is the first item in a list
///   and this line is overindented.
# fn foo() {}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L300).
