# `clippy::len_without_is_empty` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: traits or impls with a public `len` method but no corresponding `is_empty` method

## What it does

Checks for items that implement `.len()` but not
`.is_empty()`.

## Why is this bad?

It is good custom to have both methods, because for
some data structures, asking about the length will be a costly operation,
whereas `.is_empty()` can usually answer in constant time. Also it used to
lead to false positives on the [`len_zero`](len-zero-lint.md) lint – currently that
lint will ignore such entities.

## Example

```rust,ignore
impl X {
    pub fn len(&self) -> usize {
        ..
    }
}
```

Source: [`len_without_is_empty.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/len_without_is_empty.rs#L17).
