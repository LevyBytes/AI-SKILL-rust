# Unsigned integer types: examples of `funnel_shr` for `u8`, `u16`, `u32` and `u128`

## `funnel_shr` for `u8`

```rust
#![feature(funnel_shifts)]

let a = 0x82_u8;
let b = 0x36_u8;

assert_eq!(a.funnel_shr(b, 2), 0x8d);

// Using zeros as the left operand acts as a normal shift right
assert_eq!(0_u8.funnel_shr(a, 2), a >> 2);

// Shifting by 0 returns `right` unchanged
assert_eq!(b.funnel_shr(a, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shr(a, 2), a.rotate_right(2));
```

## `funnel_shr` for `u16`

```rust
#![feature(funnel_shifts)]

let a = 0xa003_u16;
let b = 0x02de_u16;

assert_eq!(a.funnel_shr(b, 4), 0x302d);

// Using zeros as the left operand acts as a normal shift right
assert_eq!(0_u16.funnel_shr(a, 4), a >> 4);

// Shifting by 0 returns `right` unchanged
assert_eq!(b.funnel_shr(a, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shr(a, 4), a.rotate_right(4));
```

## `funnel_shr` for `u32`

```rust
#![feature(funnel_shifts)]

let a = 0x010000b3_u32;
let b = 0x2fe78e45_u32;

assert_eq!(a.funnel_shr(b, 8), 0xb32fe78e);

// Using zeros as the left operand acts as a normal shift right
assert_eq!(0_u32.funnel_shr(a, 8), a >> 8);

// Shifting by 0 returns `right` unchanged
assert_eq!(b.funnel_shr(a, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shr(a, 8), a.rotate_right(8));
```

## `funnel_shr` for `u128`

```rust
#![feature(funnel_shifts)]

let a = 0x13f40000000000000000000000004f76_u128;
let b = 0x02fe78e45983acd98039000008736273_u128;

assert_eq!(a.funnel_shr(b, 16), 0x4f7602fe78e45983acd9803900000873);

// Using zeros as the left operand acts as a normal shift right
assert_eq!(0_u128.funnel_shr(a, 16), a >> 16);

// Shifting by 0 returns `right` unchanged
assert_eq!(b.funnel_shr(a, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shr(a, 16), a.rotate_right(16));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
