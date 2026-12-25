# `AtomicBool`: updating through a closure with `update`

```rust
pub fn update(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: impl FnMut(bool) -> bool,
) -> bool
```

`impl Atomic<bool>`. Stable since 1.95.0.

[The function returns the new value; the old one is returned](../update.md).

See also: [`try_update`](try-update-and-fetch-update.md#try_update).

[The function may be called several times](../update.md).

`update` takes two [`Ordering`](../../ordering-enum.md) arguments to describe the memory
ordering of this operation. The first describes the required ordering for
when the operation finally succeeds while the second describes the
required ordering for loads. These correspond to the success and failure
orderings of [`AtomicBool::compare_exchange`](compare-exchange.md) respectively.

[The success and the load ordering of the update](../update.md).

**Note:** This method is only available on platforms that support atomic operations on `u8`.

## Considerations

This method is not magic; it is not provided by the hardware, and does not act like a
critical section or mutex.

It is implemented on top of an atomic [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap), and thus is subject to
the usual drawbacks of CAS operations. In particular, be careful of the [ABA problem](https://en.wikipedia.org/wiki/ABA_problem).

## Examples

```rust

use std::sync::atomic::{AtomicBool, Ordering};

let x = AtomicBool::new(false);
assert_eq!(x.update(Ordering::SeqCst, Ordering::SeqCst, |x| !x), false);
assert_eq!(x.update(Ordering::SeqCst, Ordering::SeqCst, |x| !x), true);
assert_eq!(x.load(Ordering::SeqCst), false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1562).
