# Type: arrays, slices, tuples, references, raw pointers and function pointers

* `A` - An [array](../../language/type-system/types/array-types.md) `[T; N]`.

  > array-type → `A` *[type](type-tags-for-basic-types.md)* *[const](const-generic-values.md)*

  The tag `A` is followed by the *[type](type-tags-for-basic-types.md)* of the array followed by a *[const](const-generic-values.md)* for the array size.

* `S` - A [slice](../../language/type-system/types/slice-types.md) `[T]`.

  > slice-type → `S` *[type](type-tags-for-basic-types.md)*

  The tag `S` is followed by the *[type](type-tags-for-basic-types.md)* of the slice.

* `T` - A [tuple](../../language/type-system/types/tuple-types.md) `(T1, T2, T3, ...)`.

  > tuple-type → `T` {*[type](type-tags-for-basic-types.md)*} `E`

  The tag `T` is followed by one or more [type](type-tags-for-basic-types.md)s indicating the type of each field, followed by a terminating `E` character.

  Note that a zero-length tuple (unit) is encoded with the `u` *[basic-type](type-tags-for-basic-types.md)*.

* `w` - A [splatted type](https://github.com/rust-lang/rust/issues/153629) `#[rustc_splat] T`.

  > splatted-type → `w` {*[type](type-tags-for-basic-types.md)*}

  The tag `w` is followed by the *[type](type-tags-for-basic-types.md)* being splatted.

  Note that the splat feature is unstable and subject to change or removal.

* `R` - A [reference](../../language/type-system/types/pointer-types.md#shared-references-) `&T`.

  > ref-type →  `R` *[lifetime](lifetime-and-binder.md#lifetime)*<sub>opt</sub> *[type](type-tags-for-basic-types.md)*

  The tag `R` is followed by an optional *[lifetime](lifetime-and-binder.md#lifetime)* followed by the *[type](type-tags-for-basic-types.md)* of the reference.
  The lifetime is not included if it has been erased.

* `Q` - A [mutable reference](../../language/type-system/types/pointer-types.md#mutable-references-mut) `&mut T`.

  > mut-ref-type → `Q` *[lifetime](lifetime-and-binder.md#lifetime)*<sub>opt</sub> *[type](type-tags-for-basic-types.md)*

  The tag `Q` is followed by an optional *[lifetime](lifetime-and-binder.md#lifetime)* followed by the *[type](type-tags-for-basic-types.md)* of the mutable reference.
  The lifetime is not included if it has been erased.

* `P` - A [constant raw pointer](../../language/type-system/types/pointer-types.md#raw-pointers-const-and-mut) `*const T`.

  The tag `P` is followed by the *[type](type-tags-for-basic-types.md)* of the pointer.

  > const-ptr-type → `P` *[type](type-tags-for-basic-types.md)*

* `O` - A [mutable raw pointer](../../language/type-system/types/pointer-types.md#raw-pointers-const-and-mut) `*mut T`.

  > mut-ptr-type → `O` *[type](type-tags-for-basic-types.md)*

  The tag `O` is followed by the *[type](type-tags-for-basic-types.md)* of the pointer.

* `F` - A [function pointer](../../language/type-system/types/function-pointer-types.md) `fn(…) -> …`.

  > fn-type → `F` *fn-sig*
  >
  > fn-sig → *[binder](lifetime-and-binder.md#binder)*<sub>opt</sub> `U`<sub>opt</sub> (`K` *abi*)<sub>opt</sub> {*[type](type-tags-for-basic-types.md)*} `E` *[type](type-tags-for-basic-types.md)*
  >
  > abi → \
  >       `C` \
  >    | *[undisambiguated-identifier](identifier.md)*

  The tag `F` is followed by a *fn-sig* of the function signature.
  A *fn-sig* is the signature for a function pointer.

  It starts with an optional *[binder](lifetime-and-binder.md#binder)* which represents the higher-ranked trait bounds (`for<…>`).

  Following that is an optional `U` character which is present for an `unsafe` function.

  Following that is an optional `K` character which indicates that an *abi* is specified.
  If the ABI is not specified, it is assumed to be the `"Rust"` ABI.

  The *abi* can be the letter `C` to indicate it is the `"C"` ABI.
  Otherwise it is an *[undisambiguated-identifier](identifier.md)* of the ABI string with dashes converted to underscores.

  Following that is zero or more [type](type-tags-for-basic-types.md)s which indicate the input parameters of the function.

  Following that is the character `E` and then the *[type](type-tags-for-basic-types.md)* of the return value.

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#type).
