# `Option`: `xor`

```rust
pub fn xor(self, optb: Option<T>) -> Option<T>
```

`impl<T> Option<T>`. Stable since 1.37.0; const is nightly-only: `const_option_ops`.

Returns [`Some`](option-enum.md) if exactly one of `self`, `optb` is [`Some`](option-enum.md), otherwise returns [`None`](option-enum.md).

## Examples

```rust
let x = Some(2);
let y: Option<u32> = None;
assert_eq!(x.xor(y), Some(2));

let x: Option<u32> = None;
let y = Some(2);
assert_eq!(x.xor(y), Some(2));

let x = Some(2);
let y = Some(2);
assert_eq!(x.xor(y), None);

let x: Option<u32> = None;
let y: Option<u32> = None;
assert_eq!(x.xor(y), None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1682).
