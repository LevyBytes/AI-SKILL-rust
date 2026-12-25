# `[MaybeUninit<T>]`: `write_filled`

```rust
pub fn write_filled(&mut self, value: T) -> &mut [T]
where
    T: Clone,
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_fill`.

Fills a slice with elements by cloning `value`, returning a mutable reference to the now
initialized contents of the slice.
Any previously initialized elements will not be dropped.

This is similar to [`slice::fill`](../filling-and-copying/fill-and-fill-with.md#fill).

## Panics

This function will panic if any call to `Clone` panics.

If such a panic occurs, any elements previously initialized during this operation will be
dropped.

## Examples

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::uninit() }; 10];
let initialized = buf.write_filled(1);
assert_eq!(initialized, &mut [1; 10]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1277).
