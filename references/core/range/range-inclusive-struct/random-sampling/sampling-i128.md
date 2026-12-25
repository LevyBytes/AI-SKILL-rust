# `RangeInclusive<i128>`: sampling a random `i128` with `Distribution`

```rust
impl Distribution<i128> for RangeInclusive<i128> {
    fn sample(&self, source: &mut (impl Rng + ?Sized)) -> i128;
}
```

Nightly-only: `random`.

Chooses a random number within the range.

Every possible result value is equally likely. In other words,
this operation uses unbiased uniform sampling.

## Panics

Panics if the range is empty.

## Side-channels

[No protection against side-channel attacks through the execution time](../../../primitive-types/integer-types/random-values-with-distribution.md#side-channels).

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

Source: [`random.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/random.rs#L258).
