# `u16`: detecting UTF-16 surrogates with `is_utf16_surrogate`

```rust
#[must_use]
pub const fn is_utf16_surrogate(self) -> bool
```

`impl u16`. Nightly-only: `utf16_extra`.

Checks if the value is a Unicode surrogate code point, which are disallowed values for [`char`](../char-type/char-type.md).

## Examples

```rust
#![feature(utf16_extra)]

let low_non_surrogate = 0xA000u16;
let low_surrogate = 0xD800u16;
let high_surrogate = 0xDC00u16;
let high_non_surrogate = 0xE000u16;

assert!(!low_non_surrogate.is_utf16_surrogate());
assert!(low_surrogate.is_utf16_surrogate());
assert!(high_surrogate.is_utf16_surrogate());
assert!(!high_non_surrogate.is_utf16_surrogate());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1289).
