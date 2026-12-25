# Integer types: examples of `carrying_add` for `i8`, `i16` and `i32`

## Examples for `i8`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//   10  MAX    (a = 10 × 2^8 + 2^8 - 1)
// + -5    9    (b = -5 × 2^8 + 9)
// ---------
//    6    8    (sum = 6 × 2^8 + 8)

let (a1, a0): (i8, u8) = (10, u8::MAX);
let (b1, b0): (i8, u8) = (-5, 9);
let carry0 = false;

// u8::carrying_add for the less significant words
let (sum0, carry1) = a0.carrying_add(b0, carry0);
assert_eq!(carry1, true);

// i8::carrying_add for the most significant word
let (sum1, overflow) = a1.carrying_add(b1, carry1);
assert_eq!(overflow, false);

assert_eq!((sum1, sum0), (6, 8));
```

## Examples for `i16`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//   10  MAX    (a = 10 × 2^16 + 2^16 - 1)
// + -5    9    (b = -5 × 2^16 + 9)
// ---------
//    6    8    (sum = 6 × 2^16 + 8)

let (a1, a0): (i16, u16) = (10, u16::MAX);
let (b1, b0): (i16, u16) = (-5, 9);
let carry0 = false;

// u16::carrying_add for the less significant words
let (sum0, carry1) = a0.carrying_add(b0, carry0);
assert_eq!(carry1, true);

// i16::carrying_add for the most significant word
let (sum1, overflow) = a1.carrying_add(b1, carry1);
assert_eq!(overflow, false);

assert_eq!((sum1, sum0), (6, 8));
```

## Examples for `i32`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//   10  MAX    (a = 10 × 2^32 + 2^32 - 1)
// + -5    9    (b = -5 × 2^32 + 9)
// ---------
//    6    8    (sum = 6 × 2^32 + 8)

let (a1, a0): (i32, u32) = (10, u32::MAX);
let (b1, b0): (i32, u32) = (-5, 9);
let carry0 = false;

// u32::carrying_add for the less significant words
let (sum0, carry1) = a0.carrying_add(b0, carry0);
assert_eq!(carry1, true);

// i32::carrying_add for the most significant word
let (sum1, overflow) = a1.carrying_add(b1, carry1);
assert_eq!(overflow, false);

assert_eq!((sum1, sum0), (6, 8));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
