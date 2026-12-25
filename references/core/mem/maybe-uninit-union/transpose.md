# `MaybeUninit`: `transpose`

```rust
pub const fn transpose(self) -> [MaybeUninit<T>; N]
```

`impl<T, const N: usize> MaybeUninit<[T; N]>`. Nightly-only: `maybe_uninit_uninit_array_transpose`.

Transposes a `MaybeUninit<[T; N]>` into a `[MaybeUninit<T>; N]`.

## Examples

```rust
#![feature(maybe_uninit_uninit_array_transpose)]
# use std::mem::MaybeUninit;

let data: [MaybeUninit<u8>; 1000] = MaybeUninit::uninit().transpose();
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1615).
