# `array`: `transpose` on `[MaybeUninit<T>; N]` and `[Option<T>; N]`

## `transpose`

```rust
pub const fn transpose(self) -> MaybeUninit<[T; N]>
```

`impl<T, const N: usize> [MaybeUninit<T>; N]`. Nightly-only: `maybe_uninit_uninit_array_transpose`.

Transposes a `[MaybeUninit<T>; N]` into a `MaybeUninit<[T; N]>`.

### Examples

```rust
#![feature(maybe_uninit_uninit_array_transpose)]
# use std::mem::MaybeUninit;

let data = [MaybeUninit::<u8>::uninit(); 1000];
let data: MaybeUninit<[u8; 1000]> = data.transpose();
```

## `transpose` for `[Option<T>; N]`

```rust
pub fn transpose(self) -> Option<[T; N]>
```

`impl<T, const N: usize> [Option<T>; N]`. Nightly-only: `option_array_transpose`.

Transposes a `[Option<T>; N]` into a `Option<[T; N]>`.

### Examples

```rust
#![feature(option_array_transpose)]
# use std::option::Option;

let data = [Some(0); 1000];
let data: Option<[u8; 1000]> = data.transpose();
assert_eq!(data, Some([0; 1000]));

let data = [Some(0), None];
let data: Option<[u8; 2]> = data.transpose();
assert_eq!(data, None);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1685), [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
