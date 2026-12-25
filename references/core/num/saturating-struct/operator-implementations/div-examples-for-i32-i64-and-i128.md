# `Saturating`: `Div` with examples for `i32`, `i64` and `i128`

## `Div` for `Saturating<i32>`

```rust
impl Div for Saturating<i32>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2i32), Saturating(5i32) / Saturating(2));
assert_eq!(Saturating(i32::MAX), Saturating(i32::MAX) / Saturating(1));
assert_eq!(Saturating(i32::MIN), Saturating(i32::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0i32) / Saturating(0);
```

## `Div` for `Saturating<i64>`

```rust
impl Div for Saturating<i64>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2i64), Saturating(5i64) / Saturating(2));
assert_eq!(Saturating(i64::MAX), Saturating(i64::MAX) / Saturating(1));
assert_eq!(Saturating(i64::MIN), Saturating(i64::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0i64) / Saturating(0);
```

## `Div` for `Saturating<i128>`

```rust
impl Div for Saturating<i128>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2i128), Saturating(5i128) / Saturating(2));
assert_eq!(Saturating(i128::MAX), Saturating(i128::MAX) / Saturating(1));
assert_eq!(Saturating(i128::MIN), Saturating(i128::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0i128) / Saturating(0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L551).
