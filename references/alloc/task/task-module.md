# `alloc::task` module

Module `alloc::task`. Stable since 1.51.0.

Types and Traits for working with asynchronous tasks.

**Note**: Some of the types in this module are only available
on platforms that support atomic loads and stores of pointers.
This may be detected at compile time using
`#[cfg(target_has_atomic = "ptr")]`.

Source: [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs).
