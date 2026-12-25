# `MaybeUninit`: `assume_init_read`

```rust
pub const unsafe fn assume_init_read(&self) -> T
```

`impl<T> MaybeUninit<T>`. Stable since 1.60.0; const since 1.75.0.

Reads the value from the `MaybeUninit<T>` container. The resulting `T` is subject
to the usual drop handling.

Whenever possible, it is preferable to use [`assume_init`](assume-init.md) instead, which
prevents duplicating the content of the `MaybeUninit<T>`.

## Safety

It is up to the caller to guarantee that the `MaybeUninit<T>` really is in an initialized
state. Calling this when the content is not yet fully initialized causes undefined
behavior. The [type-level documentation](initialization-invariant.md#initialization-invariant) contains more information about
this initialization invariant.

Moreover, similar to the [`ptr::read`](../../ptr/read-function.md) function, this function creates a
bitwise copy of the contents, regardless whether the contained type
implements the [`Copy`](../../marker/copy-trait/copy-trait.md) trait or not. When using multiple copies of the
data (by calling `assume_init_read` multiple times, or first calling
`assume_init_read` and then [`assume_init`](assume-init.md)), it is your responsibility
to ensure that data may indeed be duplicated.

## Examples

Correct usage of this method:

```rust
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<u32>::uninit();
x.write(13);
let x1 = unsafe { x.assume_init_read() };
// `u32` is `Copy`, so we may read multiple times.
let x2 = unsafe { x.assume_init_read() };
assert_eq!(x1, x2);

let mut x = MaybeUninit::<Option<Vec<u32>>>::uninit();
x.write(None);
let x1 = unsafe { x.assume_init_read() };
// Duplicating a `None` value is okay, so we may read multiple times.
let x2 = unsafe { x.assume_init_read() };
assert_eq!(x1, x2);
```

*Incorrect* usage of this method:

```rust,no_run
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<Option<Vec<u32>>>::uninit();
x.write(Some(vec![0, 1, 2]));
let x1 = unsafe { x.assume_init_read() };
let x2 = unsafe { x.assume_init_read() };
// We now created two copies of the same vector, leading to a double-free ⚠️ when
// they both get dropped!
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L794).
