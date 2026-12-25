# `MaybeUninit`: `new` and `uninit`

## `new`

```rust
#[must_use = "use `forget` to avoid running Drop code"]
pub const fn new(val: T) -> MaybeUninit<T>
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.36.0.

Creates a new `MaybeUninit<T>` initialized with the given value.
It is safe to call [`assume_init`](assume-init.md) on the return value of this function.

Note that dropping a `MaybeUninit<T>` will never call `T`'s drop code.
It is your responsibility to make sure `T` gets dropped if it got initialized.

### Example

```rust
use std::mem::MaybeUninit;

let v: MaybeUninit<Vec<u8>> = MaybeUninit::new(vec![42]);
# // Prevent leaks for Miri
# unsafe { let _ = MaybeUninit::assume_init(v); }
```

## `uninit`

```rust
#[must_use]
pub const fn uninit() -> MaybeUninit<T>
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.36.0.

Creates a new `MaybeUninit<T>` in an uninitialized state.

Note that dropping a `MaybeUninit<T>` will never call `T`'s drop code.
It is your responsibility to make sure `T` gets dropped if it got initialized.

See the [type-level documentation](maybe-uninit-union.md) for some examples.

### Example

```rust
use std::mem::MaybeUninit;

let v: MaybeUninit<String> = MaybeUninit::uninit();
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L406).
