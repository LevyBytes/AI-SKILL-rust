# `[MaybeUninit<T>]`: `write_default`

```rust
pub fn write_default(&mut self) -> &mut [T]
where
    T: Default,
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_fill`.

Fills a slice with elements returned by calling [`Default::default`](../../../default-trait/implementing-default.md#default) for each index.

## Panics

This function will panic if any call to [`Default::default`](../../../default-trait/implementing-default.md#default) panics.

If such a panic occurs, any elements previously initialized during this operation will be
dropped.

## Examples

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::<usize>::uninit() }; 5];
let initialized = buf.write_default();
assert_eq!(initialized, &mut [0, 0, 0, 0, 0]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1347).
