# `clippy::doc_comment_double_space_linebreaks` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.87.0.

Message: double space used for doc comment hard line break instead of `\`

## What it does

Detects doc comments that use double spaces as hard line break, instead of backslash (`\`).

## Why is this bad?

Double spaces, when used as hard line break in doc comments, can be difficult to see, and may
accidentally be removed during automatic formatting or manual refactoring. The use of a backslash (`\`)
is clearer in this regard.

## Example

The two replacement dots (`··`) in this example represent a double space.

```rust,no_run
/// This function adds two numbers and returns the result··
/// Overflow can occur when the max value is exceeded.
fn add(l: i32, r: i32) -> i32 {
    l + r
}
```

Use instead:

```rust,no_run
/// This function adds two numbers and returns the result\
/// Overflow can occur when the max value is exceeded.
fn add(l: i32, r: i32) -> i32 {
    l + r
}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L68).
