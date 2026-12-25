# `clippy::by_ref_peekable_peek` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.98.0.

Message: Using `.by_ref().peekable().peek()` on an iterator

## What it does

Checks for usages of `Iterator::by_ref().peekable().peek()`.

## Why is this bad?

While it might look like this will allow peeking on the first
element of an iterator without consuming it and without consuming
the iterator itself, it will in practice consume the first element.

The implementation of `Peekable::peek()` produces the first element
of the underlying iterator, and stores it internally so that it can
be later produced. As a consequence, it advances the underlying
iterator, whose `.next()` method will now produce its second element.

## Example

```rust,no_run
let mut iter = [1, 2, 3].into_iter();
let x = iter.by_ref().peekable().peek();  // 1
let y = iter.by_ref().peekable().peek();  // 2
```

If this does what you intended, use the following instead, which is
shorter and clearer:

```rust,no_run
let mut iter = [1, 2, 3].into_iter();
let x = iter.next().as_ref();  // 1
let y = iter.next().as_ref();  // 2
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L210).
