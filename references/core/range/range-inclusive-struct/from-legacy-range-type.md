# `std::range::RangeInclusive`: conversion from the `std::ops` type

```rust
impl<T> From<RangeInclusive<T>> for RangeInclusive<T> {
    fn from(value: RangeInclusive<T>) -> Self;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Converts from a legacy range to a non-legacy range, potentially panicking.

## Panics

If the legacy range iterator has been exhausted,
this function will either panic or return an empty range.

## Examples

```rust
use core::range::legacy;
use core::range::RangeInclusive;

let single: legacy::RangeInclusive<i32> = 0..=1;
let single = RangeInclusive::from(single);
assert_eq!((single.start, single.last), (0, 1));

let empty: legacy::RangeInclusive<i32> = 0..=0;
let empty = RangeInclusive::from(empty);
assert_eq!((empty.start, empty.last), (0, 0));
```

```rust
# // This test requires unwinding to work.
# // Disable it when unwinding isn't available.
# #[cfg(panic = "unwind")]
# fn main() {
use core::range::legacy;
use core::range::RangeInclusive;
use std::panic::catch_unwind;

let mut exhausted: legacy::RangeInclusive<i32> = 0..=0;
exhausted.next();
let result = catch_unwind(|| RangeInclusive::from(exhausted));
// The `from` call either panicked or returned an empty range.
assert!(result.is_err() || result.is_ok_and(|range| range.is_empty()));
# }
# #[cfg(not(panic = "unwind"))]
# fn main() {}
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs#L406).
