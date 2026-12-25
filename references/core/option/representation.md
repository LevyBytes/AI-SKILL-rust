# `Option`: size and ABI guarantees

## Representation

Rust guarantees to optimize the following types `T` such that [`Option<T>`](option-enum/option-enum.md)
has the same size, alignment, and [function call ABI](../primitive-types/fn-type/abi-compatibility.md#abi-compatibility) as `T`. It is
therefore sound, when `T` is one of these types, to transmute a value `t` of
type `T` to type `Option<T>` (producing the value `Some(t)`) and to
transmute a value `Some(t)` of type `Option<T>` to type `T` (producing the
value `t`).

In some of these cases, Rust further guarantees the following:

- `transmute::<_, Option<T>>([0u8; size_of::<T>()])` is sound and produces
  `Option::<T>::None`
- `transmute::<_, [u8; size_of::<T>()]>(Option::<T>::None)` is sound and produces
  `[0u8; size_of::<T>()]`

These cases are identified by the second column:

| `T`                                                                 | Transmuting between `[0u8; size_of::<T>()]` and `Option::<T>::None` sound? |
|---------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`Box<U>`](../../alloc/boxed/box-struct/box-struct.md) (specifically, only `Box<U, Global>`)                    | when `U: Sized`                                                            |
| `&U`                                                                | when `U: Sized`                                                            |
| `&mut U`                                                            | when `U: Sized`                                                            |
| `fn`, `extern "C" fn`[^extern_fn]                                   | always                                                                     |
| [`num::NonZero*`](../num/num-module.md)                                                   | always                                                                     |
| [`ptr::NonNull<U>`](../ptr/non-null-struct/non-null-struct.md)                                                 | when `U: Sized`                                                            |
| `#[repr(transparent)]` struct around one of the types in this list. | when it holds for the inner type                                           |

[^extern_fn]: this remains true for `unsafe` variants, any argument/return types, and any other ABI: `[unsafe] extern "abi" fn` (_e.g._, `extern "system" fn`)

Under some conditions the above types `T` are also null pointer optimized when wrapped in a [`Result`](../result/representation.md#representation).

This is called the "null pointer optimization" or NPO.

It is further guaranteed that, for the cases above, one can
[`mem::transmute`](../intrinsics/transmute/transmute-function.md) from all valid values of `T` to `Option<T>` and
from `Some::<T>(_)` to `T` (but transmuting `None::<T>` to `T`
is undefined behavior).

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
