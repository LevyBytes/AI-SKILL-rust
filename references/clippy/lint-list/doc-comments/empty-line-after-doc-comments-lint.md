# `clippy::empty_line_after_doc_comments` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.70.0.

Message: empty line after doc comments

## What it does

Checks for empty lines after doc comments.

## Why is this bad?

The doc comment may have meant to be an inner doc comment, regular
comment or applied to some old code that is now commented out. If it was
intended to be a doc comment, then the empty line should be removed.

## Example

```rust,no_run
/// Some doc comment with a blank line after it.

fn f() {}

/// Docs for `old_code`
// fn old_code() {}

fn new_code() {}
```

Use instead:

```rust,no_run
//! Convert it to an inner doc comment

// Or a regular comment

/// Or remove the empty line
fn f() {}

// /// Docs for `old_code`
// fn old_code() {}

fn new_code() {}
```

Source: [`empty_line_after.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_line_after.rs#L14).
