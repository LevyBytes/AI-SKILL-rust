# `MaybeUninit`: size, alignment and ABI guarantees

## Layout

`MaybeUninit<T>` is guaranteed to have the same size, alignment, and ABI as `T`:

```rust
use std::mem::MaybeUninit;
assert_eq!(size_of::<MaybeUninit<u64>>(), size_of::<u64>());
assert_eq!(align_of::<MaybeUninit<u64>>(), align_of::<u64>());
```

However remember that a type *containing* a `MaybeUninit<T>` is not necessarily the same
layout; Rust does not in general guarantee that the fields of a `Foo<T>` have the same order as
a `Foo<U>` even if `T` and `U` have the same size and alignment. Furthermore because any bit
value is valid for a `MaybeUninit<T>` the compiler can't apply non-zero/niche-filling
optimizations, potentially resulting in a larger size:

```rust
# use std::mem::MaybeUninit;
assert_eq!(size_of::<Option<bool>>(), 1);
assert_eq!(size_of::<Option<MaybeUninit<bool>>>(), 2);
```

If `T` is FFI-safe, then so is `MaybeUninit<T>`.

While `MaybeUninit` is `#[repr(transparent)]` (indicating it guarantees the same size,
alignment, and ABI as `T`), this does *not* change any of the previous caveats. `Option<T>` and
`Option<MaybeUninit<T>>` may still have different sizes, and types containing a field of type
`T` may be laid out (and sized) differently than if that field were `MaybeUninit<T>`.
`MaybeUninit` is a union type, and `#[repr(transparent)]` on unions is unstable (see [the
tracking issue](https://github.com/rust-lang/rust/issues/60405)). Over time, the exact
guarantees of `#[repr(transparent)]` on unions may evolve, and `MaybeUninit` may or may not
remain `#[repr(transparent)]`. That said, `MaybeUninit<T>` will *always* guarantee that it has
the same size, alignment, and ABI as `T`; it's just that the way `MaybeUninit` implements that
guarantee may evolve.

Note that even though `T` and `MaybeUninit<T>` are ABI compatible it is still unsound to
transmute `&mut T` to `&mut MaybeUninit<T>` and expose that to safe code because it would allow
safe code to access uninitialized memory:

```rust,no_run
use core::mem::MaybeUninit;

fn unsound_transmute<T>(val: &mut T) -> &mut MaybeUninit<T> {
    unsafe { core::mem::transmute(val) }
}

fn main() {
    let mut code = 0;
    let code = &mut code;
    let code2 = unsound_transmute(code);
    *code2 = MaybeUninit::uninit();
    std::process::exit(*code); // UB! Accessing uninitialized memory.
}
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
