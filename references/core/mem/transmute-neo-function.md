# `std::mem::transmute_neo` function

```rust
pub const unsafe fn transmute_neo<Src, Dst>(src: Src) -> Dst
```

`std::mem::transmute_neo`, also `core::mem::transmute_neo`. Nightly-only: `transmute_neo`.

New version of `transmute`, exposed under this name so it can be iterated upon
without risking breakage to uses of "real" transmute.

Uses a `const`-`assert` to check the sizes instead of typeck hacks,
but is semantially identical to `transmute` otherwise.

It will not be stabilized under this name.

## Safety

Refer to [`transmute`](../intrinsics/transmute/transmute-function.md) for safety requirements.
This function is semantically identical to `transmute`.

## Examples

```rust
#![feature(transmute_neo)]
use std::mem::transmute_neo;

assert_eq!(unsafe { transmute_neo::<f32, u32>(0.0) }, 0);
```

```rust,compile_fail,E0080
#![feature(transmute_neo)]
use std::mem::transmute_neo;

unsafe { transmute_neo::<u32, u16>(123) };
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1274).
