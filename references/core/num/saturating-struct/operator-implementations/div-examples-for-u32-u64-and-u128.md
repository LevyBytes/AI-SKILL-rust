# `Saturating`: `Div` with examples for `u32`, `u64` and `u128`

## `Div` for `Saturating<u32>`

```rust
impl Div for Saturating<u32>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2u32), Saturating(5u32) / Saturating(2));
assert_eq!(Saturating(u32::MAX), Saturating(u32::MAX) / Saturating(1));
assert_eq!(Saturating(u32::MIN), Saturating(u32::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0u32) / Saturating(0);
```

## `Div` for `Saturating<u64>`

```rust
impl Div for Saturating<u64>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2u64), Saturating(5u64) / Saturating(2));
assert_eq!(Saturating(u64::MAX), Saturating(u64::MAX) / Saturating(1));
assert_eq!(Saturating(u64::MIN), Saturating(u64::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0u64) / Saturating(0);
```

## `Div` for `Saturating<u128>`

```rust
impl Div for Saturating<u128>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2u128), Saturating(5u128) / Saturating(2));
assert_eq!(Saturating(u128::MAX), Saturating(u128::MAX) / Saturating(1));
assert_eq!(Saturating(u128::MIN), Saturating(u128::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0u128) / Saturating(0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L551).
