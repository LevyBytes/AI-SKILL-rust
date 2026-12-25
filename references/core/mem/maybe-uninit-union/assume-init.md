# `MaybeUninit`: `assume_init`

```rust
pub const unsafe fn assume_init(self) -> T
```

`impl<T> MaybeUninit<T>`. Stable since 1.36.0; const since 1.59.0.

Extracts the value from the `MaybeUninit<T>` container. This is a great way
to ensure that the data will get dropped, because the resulting `T` is
subject to the usual drop handling.

## Safety

It is up to the caller to guarantee that the `MaybeUninit<T>` really is in an initialized
state, i.e., a state that is considered ["valid" for type `T`](../../../language/unsafety/invalid-values-by-type.md). Calling this when
the content is not yet fully initialized causes immediate undefined behavior. The
[type-level documentation](initialization-invariant.md#initialization-invariant) contains more information about this initialization
invariant.

It is a common mistake to assume that this function is safe to call on integers because they
can hold all bit patterns. It is also a common mistake to think that calling this function
is UB if any byte is uninitialized. Both of these assumptions are wrong. If that is
surprising to you, please read the [type-level documentation](initialization-invariant.md#initialization-invariant).

[Types with more invariants than being initialized, such as `Vec<T>`](../transmute-copy-function.md#safety).

## Examples

Correct usage of this method:

```rust
use std::mem::MaybeUninit;

let mut x = MaybeUninit::<bool>::uninit();
x.write(true);
let x_init = unsafe { x.assume_init() };
assert_eq!(x_init, true);
```

*Incorrect* usage of this method:

```rust,no_run
# #![allow(invalid_value)]
use std::mem::MaybeUninit;

let x: i32 = unsafe { MaybeUninit::uninit().assume_init() }; // undefined behavior! ⚠️
```

See the [type-level documentation][#examples] for more examples.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L722).
