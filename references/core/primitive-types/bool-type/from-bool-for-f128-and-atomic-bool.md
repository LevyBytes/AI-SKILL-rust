# `bool`: `From<bool>` for `f128` and `AtomicBool`

## `From<bool>` for `f128`

```rust
impl From<bool> for f128 {
    fn from(small: bool) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts a [`bool`](bool-type.md) to [`f128`](../float-types/f128-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
# #![allow(unused_features)]
#![feature(f128)]
# #[cfg(all(target_arch = "x86_64", target_os = "linux"))] {

let x = f128::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f128::from(true);
assert_eq!(y, 1.0);
# }
```

## `From<bool>` for `AtomicBool`

```rust
impl From<bool> for AtomicBool {
    fn from(b: bool) -> Self;
}
```

Stable since 1.24.0; const is nightly-only: `const_convert`.

Converts a `bool` into an `AtomicBool`.

### Examples

```rust
use std::sync::atomic::AtomicBool;
let atomic_bool = AtomicBool::from(true);
assert_eq!(format!("{atomic_bool:?}"), "true")
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L317), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
