# Integer types: random values from a `RangeInclusive` with `Distribution`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
impl Distribution<i64> for RangeInclusive<i64> {
    fn sample(&self, source: &mut (impl Rng + ?Sized)) -> i64;
}
```

Nightly-only: `random`.

Chooses a random number within the range.

Every possible result value is equally likely. In other words,
this operation uses unbiased uniform sampling.

## Panics

Panics if the range is empty.

## Side-channels

This implementation does not claim to be resistant against side-
channel attacks. In particular, the execution time of this operation
may leak information about the returned value, and not just the
values of the range bounds. While this implementation tries to
avoid operations with particularly data-dependent timing (such
as divisions), Rust as a language has no facilities for ensuring
data-independent timing, voiding all promises about side-channel-
freedom.

## Examples

A D20 dice roll:

```rust
#![feature(random)]

use std::random::{Distribution, SystemRng};
use std::range::RangeInclusive;

let roll = RangeInclusive::from(1..=20).sample(&mut SystemRng);
assert!(1 <= roll && roll <= 20);
if roll == 20 {
    println!("Wow! You achieve writing a sound linked list.");
} else {
    println!("Miri attacks!");
}
```

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/random.rs#L253).
