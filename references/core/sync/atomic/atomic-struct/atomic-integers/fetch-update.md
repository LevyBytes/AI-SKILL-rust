# Atomic integers: `fetch_update`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `fetch_update`

```rust
pub fn fetch_update<F>(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: F,
) -> Result<i64, i64>
where
    F: FnMut(i64) -> Option<i64>,
```

`impl Atomic<i64>`. Stable since 1.45.0. Deprecated since 1.99.0: renamed to `try_update` for consistency.

An alias for
`AtomicI64::try_update`
.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
