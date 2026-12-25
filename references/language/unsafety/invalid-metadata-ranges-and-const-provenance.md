# Invalid values: wide pointer metadata, `NonNull` ranges and const contexts

r[undefined.validity.wide]

* The [metadata](../type-system/dynamically-sized-types.md) of a wide reference, [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), or raw pointer must match the type of the [unsized tail](../type-system/dynamically-sized-types.md):
  * `dyn Trait` metadata must be a pointer to a compiler-generated vtable for `Trait`. (For raw pointers, this requirement remains a subject of some debate.)
  * Slice (`[T]`) and `str` metadata must be a valid `usize`.

  In addition, for a wide reference or [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), the metadata is invalid if it makes the total size of the pointed-to value (as determined by `size_of_val`) bigger than `isize::MAX`.

  > [!NOTE]
  > This bound is on the size of the entire pointed-to value, not just its unsized tail, and it constrains `dyn Trait` metadata just as it does a slice or `str` length. A valid vtable describes an erased type no larger than `isize::MAX`, but a sized prefix can still carry the total past the limit.

r[undefined.validity.valid-range]

* If a type has a custom range of valid values, then a valid value must be in that range. In the standard library, this affects [`NonNull<T>`](../../core/ptr/non-null-struct/non-null-struct.md) and [`NonZero<T>`](../../core/num/non-zero-struct/non-zero-struct.md).

  > [!NOTE]
  > `rustc` achieves this with the unstable `rustc_layout_scalar_valid_range_*` attributes.

r[undefined.validity.const-provenance]

* **In [const contexts](../constant-evaluation/const-context.md)**: In addition to what is described above, further provenance-related requirements apply during const evaluation. Any value that holds pure integer data (the `i*`/`u*`/`f*` types as well as `bool` and `char`, enum discriminants, and slice [metadata](../type-system/dynamically-sized-types.md)) must not carry any provenance. Any value that holds pointer data (references, raw pointers, function pointers, and `dyn Trait` metadata) must either carry no provenance, or all bytes must be fragments of the same original pointer value in the correct order.

  This implies that transmuting or otherwise reinterpreting a pointer (reference, raw pointer, or function pointer) into a non-pointer type (such as integers) is undefined behavior if the pointer had provenance.

  > [!EXAMPLE]
  > All of the following are UB:
  >
  > ```rust,compile_fail
  > # use core::mem::MaybeUninit;
  > # use core::ptr;
  > // We cannot reinterpret a pointer with provenance as an integer,
  > // as then the bytes of the integer will have provenance.
  > const _: usize = {
  >     let ptr = &0;
  >     unsafe { (&raw const ptr as *const usize).read() }
  > };
  >
  > // We cannot rearrange the bytes of a pointer with provenance and
  > // then interpret them as a reference, as then a value holding
  > // pointer data will have pointer fragments in the wrong order.
  > const _: &i32 = {
  >     let mut ptr = &0;
  >     let ptr_bytes = &raw mut ptr as *mut MaybeUninit::<u8>;
  >     unsafe { ptr::swap(ptr_bytes.add(1), ptr_bytes.add(2)) };
  >     ptr
  > };
  > ```

r[undefined.validity.undef]
**Note:** Uninitialized memory is also implicitly invalid for any type that has a restricted set of valid values. In other words, the only cases in which reading uninitialized memory is permitted are inside `union`s and in "padding" (the gaps between the fields of a type).

Source: [`behavior-considered-undefined`](https://doc.rust-lang.org/1.100.1/reference/behavior-considered-undefined.html#invalid-values).
