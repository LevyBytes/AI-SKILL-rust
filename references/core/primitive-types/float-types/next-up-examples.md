# Float types: examples of `next_up` for `f16`, `f32` and `f128`

## `next_up` for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

// f16::EPSILON is the difference between 1.0 and the next number up.
assert_eq!(1.0f16.next_up(), 1.0 + f16::EPSILON);
// But not for most numbers.
assert!(0.1f16.next_up() < 0.1 + f16::EPSILON);
assert_eq!(4356f16.next_up(), 4360.0);
# }
```

## `next_up` for `f32`

```rust
// f32::EPSILON is the difference between 1.0 and the next number up.
assert_eq!(1.0f32.next_up(), 1.0 + f32::EPSILON);
// But not for most numbers.
assert!(0.1f32.next_up() < 0.1 + f32::EPSILON);
assert_eq!(16777216f32.next_up(), 16777218.0);
```

## `next_up` for `f128`

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128)] {

// f128::EPSILON is the difference between 1.0 and the next number up.
assert_eq!(1.0f128.next_up(), 1.0 + f128::EPSILON);
// But not for most numbers.
assert!(0.1f128.next_up() < 0.1 + f128::EPSILON);
assert_eq!(4611686018427387904f128.next_up(), 4611686018427387904.000000000000001);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L677), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L890), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L889), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L679).
