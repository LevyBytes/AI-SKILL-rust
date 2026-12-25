# `MaybeUninit`: `array_assume_init`

```rust
pub const unsafe fn array_assume_init<const N: usize>(array: [Self; N]) -> [T; N]
```

`impl<T> MaybeUninit<T>`. Nightly-only: `maybe_uninit_array_assume_init`.

Extracts the values from an array of `MaybeUninit` containers.

## Safety

It is up to the caller to guarantee that all elements of the array are
in an initialized state.

## Examples

```rust
#![feature(maybe_uninit_array_assume_init)]
use std::mem::MaybeUninit;

let mut array: [MaybeUninit<i32>; 3] = [MaybeUninit::uninit(); 3];
array[0].write(0);
array[1].write(1);
array[2].write(2);

// SAFETY: Now safe as we initialised all elements
let array = unsafe {
    MaybeUninit::array_assume_init(array)
};

assert_eq!(array, [0, 1, 2]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1048).
