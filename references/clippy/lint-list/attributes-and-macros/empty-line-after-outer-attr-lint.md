# `clippy::empty_line_after_outer_attr` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: empty line after outer attribute

## What it does

Checks for empty lines after outer attributes

## Why is this bad?

The attribute may have meant to be an inner attribute (`#![attr]`). If
it was meant to be an outer attribute (`#[attr]`) then the empty line
should be removed

## Example

```rust,no_run
#[allow(dead_code)]

fn not_quite_good_code() {}
```

Use instead:

```rust,no_run
// Good (as inner attribute)
#![allow(dead_code)]

fn this_is_fine() {}

// or

// Good (as outer attribute)
#[allow(dead_code)]
fn this_is_fine_too() {}
```

Source: [`empty_line_after.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_line_after.rs#L55).
