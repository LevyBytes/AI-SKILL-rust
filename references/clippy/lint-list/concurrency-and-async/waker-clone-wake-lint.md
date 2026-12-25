# `clippy::waker_clone_wake` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.75.0.

Message: cloning a `Waker` only to wake it

## What it does

Checks for usage of `waker.clone().wake()`

## Why is this bad?

Cloning the waker is not necessary, `wake_by_ref()` enables the same operation
without extra cloning/dropping.

## Example

```rust,ignore
waker.clone().wake();
```

Should be written

```rust,ignore
waker.wake_by_ref();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4903).
