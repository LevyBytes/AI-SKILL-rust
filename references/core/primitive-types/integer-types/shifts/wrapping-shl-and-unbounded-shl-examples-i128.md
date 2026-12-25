# Integer types: examples of `unbounded_shl` for `i128`

## `unbounded_shl` for `i128`

```rust
assert_eq!(0x1_i128.unbounded_shl(4), 0x10);
assert_eq!(0x1_i128.unbounded_shl(129), 0);
assert_eq!(0b101_i128.unbounded_shl(0), 0b101);
assert_eq!(0b101_i128.unbounded_shl(1), 0b1010);
assert_eq!(0b101_i128.unbounded_shl(2), 0b10100);
assert_eq!(42_i128.unbounded_shl(128), 0);
assert_eq!(42_i128.unbounded_shl(1).unbounded_shl(127), 0);
assert_eq!((-13_i128).unbounded_shl(128), 0);
assert_eq!((-13_i128).unbounded_shl(1).unbounded_shl(127), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
