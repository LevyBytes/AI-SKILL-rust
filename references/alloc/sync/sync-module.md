# `alloc::sync` module and platforms without atomic pointers

Module `alloc::sync`. Stable since 1.0.0.

Thread-safe reference-counting pointers.

See the [`Arc<T>`](arc-struct/arc-struct.md) documentation for more details.

**Note**: This module is only available on platforms that support atomic
loads and stores of pointers. This may be detected at compile time using
`#[cfg(target_has_atomic = "ptr")]`.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs).
