# Atomic integers: `from_ptr_raw`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_ptr_raw`

```rust
pub const fn from_ptr_raw(ptr: *mut i64) -> *const AtomicI64
```

`impl Atomic<i64>`. Nightly-only: `atomic_volatile`.

Creates a new pointer to an atomic integer from a pointer.

This is useful if you want to do volatile atomic accesses, and thus avoid creating
a reference to the destination.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
