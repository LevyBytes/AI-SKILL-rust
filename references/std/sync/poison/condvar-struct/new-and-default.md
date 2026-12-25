# `Condvar`: `new` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> Condvar
```

`impl Condvar`. Stable since 1.0.0; const since 1.63.0.

Creates a new condition variable which is ready to be waited on and
notified.

### Examples

```rust
use std::sync::Condvar;

let condvar = Condvar::new();
```

## `Default` for `Condvar`

```rust
impl Default for Condvar {
    fn default() -> Condvar;
}
```

Stable since 1.10.0.

Creates a `Condvar` which is ready to be waited on and notified.

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/condvar.rs#L64).
