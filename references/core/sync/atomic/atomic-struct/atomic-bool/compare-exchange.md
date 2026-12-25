# `AtomicBool`: conditional store with `compare_exchange`

```rust
pub fn compare_exchange(
    &self,
    current: bool,
    new: bool,
    success: Ordering,
    failure: Ordering,
) -> Result<bool, bool>
```

`impl Atomic<bool>`. Stable since 1.10.0; const is nightly-only: `const_atomic`.

Stores a value into the [`bool`](../../../../primitive-types/bool-type/bool-type.md) if the current value is the same as the `current` value.

[The returned `Result` holds the previous value](../compare-exchange.md).

[The two `Ordering` arguments of `compare_exchange`](../compare-exchange.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

## Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let some_bool = AtomicBool::new(true);

assert_eq!(some_bool.compare_exchange(true,
                                      false,
                                      Ordering::Acquire,
                                      Ordering::Relaxed),
           Ok(true));
assert_eq!(some_bool.load(Ordering::Relaxed), false);

assert_eq!(some_bool.compare_exchange(true, true,
                                      Ordering::SeqCst,
                                      Ordering::Acquire),
           Err(false));
assert_eq!(some_bool.load(Ordering::Relaxed), false);
```

## Considerations

`compare_exchange` is a [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap) and thus exhibits the usual downsides
of CAS operations. In particular, a load of the value followed by a successful
`compare_exchange` with the previous load *does not ensure* that other threads have not
changed the value in the interim. This is usually important when the *equality* check in
the `compare_exchange` is being used to check the *identity* of a value, but equality
does not necessarily imply identity. In this case, `compare_exchange` can lead to the
[ABA problem](https://en.wikipedia.org/wiki/ABA_problem).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1034).
