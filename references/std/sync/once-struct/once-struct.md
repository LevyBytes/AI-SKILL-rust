# `std::sync::Once` struct

`std::sync::Once`.

```rust
pub struct Once { /* private fields */ }
```

Stable since 1.0.0.

A low-level synchronization primitive for one-time global execution.

Previously this was the only "execute once" synchronization in `std`.
Other libraries implemented novel synchronizing types with `Once`, like
[`OnceLock<T>`](../once-lock-struct/once-lock-struct.md) or [`LazyLock<T, F>`](../lazy-lock-struct/lazy-lock-struct.md), before those were added to `std`.
`OnceLock<T>` in particular supersedes `Once` in functionality and should
be preferred for the common case where the `Once` is associated with data.

This type can only be constructed with [`Once::new()`](new-and-default.md#new).

## Examples

```rust
use std::sync::Once;

static START: Once = Once::new();

START.call_once(|| {
    // run initialization here
});
```

## Trait implementations

```rust
impl UnwindSafe for Once
impl RefUnwindSafe for Once
impl Debug for Once
impl Default for Once
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L35).
