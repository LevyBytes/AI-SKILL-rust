# `clippy::double_ended_iterator_last` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.86.0.

Message: using `Iterator::last` on a `DoubleEndedIterator`

## What it does

Checks for `Iterator::last` being called on a  `DoubleEndedIterator`, which can be replaced
with `DoubleEndedIterator::next_back`.

## Why is this bad?

`Iterator::last` is implemented by consuming the iterator, which is unnecessary if
the iterator is a `DoubleEndedIterator`. Since Rust traits do not allow specialization,
`Iterator::last` cannot be optimized for `DoubleEndedIterator`.

## Example

```rust,no_run
let last_arg = "echo hello world".split(' ').last();
```

Use instead:

```rust,no_run
let last_arg = "echo hello world".split(' ').next_back();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L546).
