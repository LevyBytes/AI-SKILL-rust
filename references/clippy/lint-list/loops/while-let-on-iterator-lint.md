# `clippy::while_let_on_iterator` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using a `while let` loop instead of a for loop on an iterator

## What it does

Checks for `while let` expressions on iterators.

## Why is this bad?

Readability. A simple `for` loop is shorter and conveys
the intent better.

## Example

```rust,ignore
while let Some(val) = iter.next() {
    ..
}
```

Use instead:

```rust,ignore
for val in &mut iter {
    ..
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L790).
