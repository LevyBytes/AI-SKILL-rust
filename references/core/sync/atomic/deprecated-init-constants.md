# `ATOMIC_BOOL_INIT`, `ATOMIC_ISIZE_INIT` and `ATOMIC_USIZE_INIT`: deprecated initial values

## `ATOMIC_BOOL_INIT`

```rust
pub const ATOMIC_BOOL_INIT: AtomicBool;
```

`std::sync::atomic::ATOMIC_BOOL_INIT`, also `core::sync::atomic::ATOMIC_BOOL_INIT`. Stable since 1.0.0. Deprecated since 1.34.0: the `new` function is now preferred.

An [`AtomicBool`](atomic-bool-alias.md) initialized to `false`.

## `ATOMIC_ISIZE_INIT`

```rust
pub const ATOMIC_ISIZE_INIT: AtomicIsize;
```

`std::sync::atomic::ATOMIC_ISIZE_INIT`, also `core::sync::atomic::ATOMIC_ISIZE_INIT`. Stable since 1.0.0. Deprecated since 1.34.0: the `new` function is now preferred.

An [`AtomicIsize`](atomic-isize-and-atomic-usize.md) initialized to `0`.

## `ATOMIC_USIZE_INIT`

```rust
pub const ATOMIC_USIZE_INIT: AtomicUsize;
```

`std::sync::atomic::ATOMIC_USIZE_INIT`, also `core::sync::atomic::ATOMIC_USIZE_INIT`. Stable since 1.0.0. Deprecated since 1.34.0: the `new` function is now preferred.

An [`AtomicUsize`](atomic-isize-and-atomic-usize.md) initialized to `0`.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L537).
