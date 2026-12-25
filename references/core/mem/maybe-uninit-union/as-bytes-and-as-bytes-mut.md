# `MaybeUninit`: `as_bytes` and `as_bytes_mut`

## `as_bytes`

```rust
pub const fn as_bytes(&self) -> &[MaybeUninit<u8>]
```

`impl<T> MaybeUninit<T>`. Nightly-only: `maybe_uninit_as_bytes`.

Returns the contents of this `MaybeUninit` as a slice of potentially uninitialized bytes.

Note that even if the contents of a `MaybeUninit` have been initialized, the value may still
contain padding bytes which are left uninitialized.

### Examples

```rust
#![feature(maybe_uninit_as_bytes)]
use std::mem::MaybeUninit;

let val = 0x12345678_i32;
let uninit = MaybeUninit::new(val);
let uninit_bytes = uninit.as_bytes();
let bytes = unsafe { uninit_bytes.assume_init_ref() };
assert_eq!(bytes, val.to_ne_bytes());
```

## `as_bytes_mut`

```rust
pub const fn as_bytes_mut(&mut self) -> &mut [MaybeUninit<u8>]
```

`impl<T> MaybeUninit<T>`. Nightly-only: `maybe_uninit_as_bytes`.

Returns the contents of this `MaybeUninit` as a mutable slice of potentially uninitialized
bytes.

Note that even if the contents of a `MaybeUninit` have been initialized, the value may still
contain padding bytes which are left uninitialized.

### Examples

```rust
#![feature(maybe_uninit_as_bytes)]
use std::mem::MaybeUninit;

let val = 0x12345678_i32;
let mut uninit = MaybeUninit::new(val);
let uninit_bytes = uninit.as_bytes_mut();
if cfg!(target_endian = "little") {
    uninit_bytes[0].write(0xcd);
} else {
    uninit_bytes[3].write(0xcd);
}
let val2 = unsafe { uninit.assume_init() };
assert_eq!(val2, 0x123456cd);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1078).
