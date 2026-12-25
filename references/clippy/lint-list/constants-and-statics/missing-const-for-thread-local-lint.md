# `clippy::missing_const_for_thread_local` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.77.0.

Message: suggest using `const` in `thread_local!` macro

## What it does

Suggests to use `const` in `thread_local!` macro if possible.

## Why is this bad?

The `thread_local!` macro wraps static declarations and makes them thread-local.
It supports using a `const` keyword that may be used for declarations that can
be evaluated as a constant expression. This can enable a more efficient thread
local implementation that can avoid lazy initialization. For types that do not
need to be dropped, this can enable an even more efficient implementation that
does not need to track any additional state.

https://doc.rust-lang.org/std/macro.thread_local.html

## Example

```rust,no_run
thread_local! {
    static BUF: String = String::new();
}
```

Use instead:

```rust,no_run
thread_local! {
    static BUF: String = const { String::new() };
}
```

## Past names

- `clippy::thread_local_initializer_can_be_made_const`

Source: [`missing_const_for_thread_local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/missing_const_for_thread_local.rs#L12).
