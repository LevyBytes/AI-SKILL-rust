# `clippy::let_underscore_lock` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.43.0.

Message: non-binding `let` on a synchronization lock

## What it does

Checks for `let _ = sync_lock`. This supports `mutex` and `rwlock` in
`parking_lot`. For `std` locks see the `rustc` lint
[`let_underscore_lock`](../../../compiler/lint-list/unused-code/let-underscore-lock-lint.md)

## Why is this bad?

This statement immediately drops the lock instead of
extending its lifetime to the end of the scope, which is often not intended.
To extend lock lifetime to the end of the scope, use an underscore-prefixed
name instead (i.e. _lock). If you want to explicitly drop the lock,
`std::mem::drop` conveys your intention better and is less error-prone.

## Example

```rust,ignore
let _ = mutex.lock();
```

Use instead:

```rust,ignore
let _lock = mutex.lock();
```

Source: [`let_underscore.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_underscore.rs#L40).
