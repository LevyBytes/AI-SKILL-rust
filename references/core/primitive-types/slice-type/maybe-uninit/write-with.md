# `[MaybeUninit<T>]`: `write_with`

```rust
pub fn write_with<F>(&mut self, f: F) -> &mut [T]
where
    F: FnMut(usize) -> T,
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_fill`.

Fills a slice with elements returned by calling a closure for each index.

This method uses a closure to create new values. If you'd rather `Clone` a given value, use
[`slice::write_filled`](write-filled.md). If you want to use the `Default` trait to generate values, use
[`slice::write_default`](write-default.md).

## Panics

This function will panic if any call to the provided closure panics.

If such a panic occurs, any elements previously initialized during this operation will be
dropped.

## Examples

```rust
#![feature(maybe_uninit_fill)]
use std::mem::MaybeUninit;

let mut buf = [const { MaybeUninit::<usize>::uninit() }; 5];
let initialized = buf.write_with(|idx| idx + 1);
assert_eq!(initialized, &mut [1, 2, 3, 4, 5]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1310).
