# `[MaybeUninit<T>]`: `as_bytes` and `as_bytes_mut`

## `as_bytes`

```rust
pub const fn as_bytes(&self) -> &[MaybeUninit<u8>]
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_as_bytes`.

Returns the contents of this `MaybeUninit` as a slice of potentially uninitialized bytes.

Note that even if the contents of a `MaybeUninit` have been initialized, the value may still
contain padding bytes which are left uninitialized.

### Examples

```rust
#![feature(maybe_uninit_as_bytes)]
use std::mem::MaybeUninit;

let uninit = [MaybeUninit::new(0x1234u16), MaybeUninit::new(0x5678u16)];
let uninit_bytes = uninit.as_bytes();
let bytes = unsafe { uninit_bytes.assume_init_ref() };
let val1 = u16::from_ne_bytes(bytes[0..2].try_into().unwrap());
let val2 = u16::from_ne_bytes(bytes[2..4].try_into().unwrap());
assert_eq!(&[val1, val2], &[0x1234u16, 0x5678u16]);
```

## `as_bytes_mut`

```rust
pub const fn as_bytes_mut(&mut self) -> &mut [MaybeUninit<u8>]
```

`impl<T> [MaybeUninit<T>]`. Nightly-only: `maybe_uninit_as_bytes`.

Returns the contents of this `MaybeUninit` slice as a mutable slice of potentially
uninitialized bytes.

Note that even if the contents of a `MaybeUninit` have been initialized, the value may still
contain padding bytes which are left uninitialized.

### Examples

```rust
#![feature(maybe_uninit_as_bytes)]
use std::mem::MaybeUninit;

let mut uninit = [MaybeUninit::<u16>::uninit(), MaybeUninit::<u16>::uninit()];
let uninit_bytes = uninit.as_bytes_mut();
uninit_bytes.write_copy_of_slice(&[0x12, 0x34, 0x56, 0x78]);
let vals = unsafe { uninit.assume_init_ref() };
if cfg!(target_endian = "little") {
    assert_eq!(vals, &[0x3412u16, 0x7856u16]);
} else {
    assert_eq!(vals, &[0x1234u16, 0x5678u16]);
}
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1495).
