# Atomic integers: `try_update`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `try_update`

```rust
pub fn try_update(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: impl FnMut(i64) -> Option<i64>,
) -> Result<i64, i64>
```

`impl Atomic<i64>`. Stable since 1.95.0.

[The function returns an optional new value; the result holds the previous one](../try-update-and-fetch-update.md#try_update-for-atomicmut-t).

See also: [`update`](update.md).

[The function may be called several times while it returns `Some(_)`](../try-update-and-fetch-update.md#try_update-for-atomicmut-t).

`try_update` takes two [`Ordering`](../../ordering-enum.md) arguments to describe the memory ordering of this operation.
The first describes the required ordering for when the operation finally succeeds while the second
describes the required ordering for loads. These correspond to the success and failure orderings of
[`AtomicI64::compare_exchange`](compare-exchange.md)
respectively.

[The success and the load ordering of the update](../update.md).

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`:

**Note**: This method is only available on platforms that support atomic operations on
[`i64`](../../../../primitive-types/integer-types/signed-types.md).

For `i128`:

**Note**: This method is only available on platforms that support atomic operations on
[`i128`](../../../../primitive-types/integer-types/c-abi-compatibility.md).

### Considerations

This method is not magic; it is not provided by the hardware, and does not act like a
critical section or mutex.

It is implemented on top of an atomic [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap), and thus is subject to
the usual drawbacks of CAS operations. In particular, be careful of the [ABA problem](https://en.wikipedia.org/wiki/ABA_problem)
if this atomic integer is an index or more generally if knowledge of only the *bitwise value*
of the atomic is not in and of itself sufficient to ensure any required preconditions.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{AtomicI64, Ordering};

let x = AtomicI64::new(7);
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |_| None), Err(7));
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |x| Some(x + 1)), Ok(7));
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |x| Some(x + 1)), Ok(8));
assert_eq!(x.load(Ordering::SeqCst), 9);
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let x = AtomicI128::new(7);
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |_| None), Err(7));
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |x| Some(x + 1)), Ok(7));
assert_eq!(x.try_update(Ordering::SeqCst, Ordering::SeqCst, |x| Some(x + 1)), Ok(8));
assert_eq!(x.load(Ordering::SeqCst), 9);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
