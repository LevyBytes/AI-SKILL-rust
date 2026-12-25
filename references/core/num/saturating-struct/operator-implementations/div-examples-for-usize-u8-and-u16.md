# `Saturating`: `Div` with examples for `usize`, `u8` and `u16`

## `Div` for `Saturating<usize>`

```rust
impl Div for Saturating<usize>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2usize), Saturating(5usize) / Saturating(2));
assert_eq!(Saturating(usize::MAX), Saturating(usize::MAX) / Saturating(1));
assert_eq!(Saturating(usize::MIN), Saturating(usize::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0usize) / Saturating(0);
```

## `Div` for `Saturating<u8>`

```rust
impl Div for Saturating<u8>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2u8), Saturating(5u8) / Saturating(2));
assert_eq!(Saturating(u8::MAX), Saturating(u8::MAX) / Saturating(1));
assert_eq!(Saturating(u8::MIN), Saturating(u8::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0u8) / Saturating(0);
```

## `Div` for `Saturating<u16>`

```rust
impl Div for Saturating<u16>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2u16), Saturating(5u16) / Saturating(2));
assert_eq!(Saturating(u16::MAX), Saturating(u16::MAX) / Saturating(1));
assert_eq!(Saturating(u16::MIN), Saturating(u16::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0u16) / Saturating(0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L551).
