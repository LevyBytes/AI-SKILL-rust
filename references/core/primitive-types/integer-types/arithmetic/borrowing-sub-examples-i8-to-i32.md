# Integer types: examples of `borrowing_sub` for `i8`, `i16` and `i32`

## Examples for `i8`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//    6    8    (a = 6 × 2^8 + 8)
// - -5    9    (b = -5 × 2^8 + 9)
// ---------
//   10  MAX    (diff = 10 × 2^8 + 2^8 - 1)

let (a1, a0): (i8, u8) = (6, 8);
let (b1, b0): (i8, u8) = (-5, 9);
let borrow0 = false;

// u8::borrowing_sub for the less significant words
let (diff0, borrow1) = a0.borrowing_sub(b0, borrow0);
assert_eq!(borrow1, true);

// i8::borrowing_sub for the most significant word
let (diff1, overflow) = a1.borrowing_sub(b1, borrow1);
assert_eq!(overflow, false);

assert_eq!((diff1, diff0), (10, u8::MAX));
```

## Examples for `i16`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//    6    8    (a = 6 × 2^16 + 8)
// - -5    9    (b = -5 × 2^16 + 9)
// ---------
//   10  MAX    (diff = 10 × 2^16 + 2^16 - 1)

let (a1, a0): (i16, u16) = (6, 8);
let (b1, b0): (i16, u16) = (-5, 9);
let borrow0 = false;

// u16::borrowing_sub for the less significant words
let (diff0, borrow1) = a0.borrowing_sub(b0, borrow0);
assert_eq!(borrow1, true);

// i16::borrowing_sub for the most significant word
let (diff1, overflow) = a1.borrowing_sub(b1, borrow1);
assert_eq!(overflow, false);

assert_eq!((diff1, diff0), (10, u16::MAX));
```

## Examples for `i32`

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//    6    8    (a = 6 × 2^32 + 8)
// - -5    9    (b = -5 × 2^32 + 9)
// ---------
//   10  MAX    (diff = 10 × 2^32 + 2^32 - 1)

let (a1, a0): (i32, u32) = (6, 8);
let (b1, b0): (i32, u32) = (-5, 9);
let borrow0 = false;

// u32::borrowing_sub for the less significant words
let (diff0, borrow1) = a0.borrowing_sub(b0, borrow0);
assert_eq!(borrow1, true);

// i32::borrowing_sub for the most significant word
let (diff1, overflow) = a1.borrowing_sub(b1, borrow1);
assert_eq!(overflow, false);

assert_eq!((diff1, diff0), (10, u32::MAX));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
