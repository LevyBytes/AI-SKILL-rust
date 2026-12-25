# `Saturating`: `Div` with examples for `isize`, `i8` and `i16`

## `Div` for `Saturating<isize>`

```rust
impl Div for Saturating<isize>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2isize), Saturating(5isize) / Saturating(2));
assert_eq!(Saturating(isize::MAX), Saturating(isize::MAX) / Saturating(1));
assert_eq!(Saturating(isize::MIN), Saturating(isize::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0isize) / Saturating(0);
```

## `Div` for `Saturating<i8>`

```rust
impl Div for Saturating<i8>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2i8), Saturating(5i8) / Saturating(2));
assert_eq!(Saturating(i8::MAX), Saturating(i8::MAX) / Saturating(1));
assert_eq!(Saturating(i8::MIN), Saturating(i8::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0i8) / Saturating(0);
```

## `Div` for `Saturating<i16>`

```rust
impl Div for Saturating<i16>
```

Stable since 1.74.0; const is nightly-only: `const_ops`.

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(2i16), Saturating(5i16) / Saturating(2));
assert_eq!(Saturating(i16::MAX), Saturating(i16::MAX) / Saturating(1));
assert_eq!(Saturating(i16::MIN), Saturating(i16::MIN) / Saturating(1));
```

```rust,should_panic
use std::num::Saturating;

let _ = Saturating(0i16) / Saturating(0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L551).
