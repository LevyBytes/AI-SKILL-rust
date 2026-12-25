# `AtomicBool`: conditional store in a loop with `compare_exchange_weak`

```rust
pub fn compare_exchange_weak(
    &self,
    current: bool,
    new: bool,
    success: Ordering,
    failure: Ordering,
) -> Result<bool, bool>
```

`impl Atomic<bool>`. Stable since 1.10.0; const is nightly-only: `const_atomic`.

Stores a value into the [`bool`](../../../../primitive-types/bool-type/bool-type.md) if the current value is the same as the `current` value.

Unlike [`AtomicBool::compare_exchange`](compare-exchange.md), this function is allowed to spuriously fail even when the
comparison succeeds, which can result in more efficient code on some platforms. The
return value is a result indicating whether the new value was written and containing the
previous value.

[The two `Ordering` arguments of `compare_exchange_weak`](../compare-exchange-weak.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

## Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let val = AtomicBool::new(false);

let new = true;
let mut old = val.load(Ordering::Relaxed);
loop {
    match val.compare_exchange_weak(old, new, Ordering::SeqCst, Ordering::Relaxed) {
        Ok(_) => break,
        Err(x) => old = x,
    }
}
```

## Considerations

`compare_exchange` is a [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap) and thus exhibits the usual downsides
of CAS operations. In particular, a load of the value followed by a successful
`compare_exchange` with the previous load *does not ensure* that other threads have not
changed the value in the interim. This is usually important when the *equality* check in
the `compare_exchange` is being used to check the *identity* of a value, but equality
does not necessarily imply identity. In this case, `compare_exchange` can lead to the
[ABA problem](https://en.wikipedia.org/wiki/ABA_problem).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1137).
