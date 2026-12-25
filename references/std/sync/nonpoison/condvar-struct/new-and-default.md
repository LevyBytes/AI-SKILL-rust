# `nonpoison::Condvar`: `new` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> Condvar
```

`impl Condvar`. Nightly-only: `nonpoison_condvar`.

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

Nightly-only: `nonpoison_condvar`.

Creates a `Condvar` which is ready to be waited on and notified.

Source: [`condvar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/condvar.rs#L67).
