# Unsigned integer types: examples of `funnel_shl` for `u8`, `u16`, `u32` and `u128`

## `funnel_shl` for `u8`

```rust
#![feature(funnel_shifts)]

let a = 0x82_u8;
let b = 0x36_u8;

assert_eq!(a.funnel_shl(b, 2), 0x08);

// Using zeros as the right operand acts as a normal shift left
assert_eq!(a.funnel_shl(0, 2), a << 2);

// Shifting by 0 returns `self` unchanged
assert_eq!(a.funnel_shl(b, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shl(a, 2), a.rotate_left(2));
```

## `funnel_shl` for `u16`

```rust
#![feature(funnel_shifts)]

let a = 0xa003_u16;
let b = 0x02de_u16;

assert_eq!(a.funnel_shl(b, 4), 0x0030);

// Using zeros as the right operand acts as a normal shift left
assert_eq!(a.funnel_shl(0, 4), a << 4);

// Shifting by 0 returns `self` unchanged
assert_eq!(a.funnel_shl(b, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shl(a, 4), a.rotate_left(4));
```

## `funnel_shl` for `u32`

```rust
#![feature(funnel_shifts)]

let a = 0x010000b3_u32;
let b = 0x2fe78e45_u32;

assert_eq!(a.funnel_shl(b, 8), 0x0000b32f);

// Using zeros as the right operand acts as a normal shift left
assert_eq!(a.funnel_shl(0, 8), a << 8);

// Shifting by 0 returns `self` unchanged
assert_eq!(a.funnel_shl(b, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shl(a, 8), a.rotate_left(8));
```

## `funnel_shl` for `u128`

```rust
#![feature(funnel_shifts)]

let a = 0x13f40000000000000000000000004f76_u128;
let b = 0x02fe78e45983acd98039000008736273_u128;

assert_eq!(a.funnel_shl(b, 16), 0x0000000000000000000000004f7602fe);

// Using zeros as the right operand acts as a normal shift left
assert_eq!(a.funnel_shl(0, 16), a << 16);

// Shifting by 0 returns `self` unchanged
assert_eq!(a.funnel_shl(b, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shl(a, 16), a.rotate_left(16));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
