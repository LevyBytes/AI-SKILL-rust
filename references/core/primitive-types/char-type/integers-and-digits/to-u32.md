# `char`: `to_u32`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_u32(self) -> u32
```

`impl char`. Nightly-only: `char_to_u32`; const is nightly-only: `char_to_u32`.

Returns the code point value as a `u32`.

## Examples

```rust
#![feature(char_to_u32)]

let ascii = 'a';
let heart = '❤';

assert_eq!(ascii.to_u32(), 97_u32);
assert_eq!(heart.to_u32(), 0x2764_u32);
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1840).
