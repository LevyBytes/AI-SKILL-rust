# `clippy::four_forward_slashes` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.73.0.

Message: comments with 4 forward slashes (`////`) likely intended to be doc comments (`///`)

## What it does

Checks for outer doc comments written with 4 forward slashes (`////`).

## Why is this bad?

This is (probably) a typo, and results in it not being a doc comment; just a regular
comment.

## Example

```rust,no_run
//// My amazing data structure
pub struct Foo {
    // ...
}
```

Use instead:

```rust,no_run
/// My amazing data structure
pub struct Foo {
    // ...
}
```

Source: [`four_forward_slashes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/four_forward_slashes.rs#L11).
