# `std::mem` module

Module `std::mem`, also `core::mem`. Stable since 1.0.0.

Basic functions for dealing with memory, values, and types.

The contents of this module can be seen as belonging to a few families:

* [`drop`](drop-function.md), [`replace`](replace-function.md), [`swap`](swap-function.md), and [`take`](take-function.md)
  are safe functions for moving values in particular ways.
  They are useful in everyday Rust code.

* [`size_of`](size-of-function.md), [`size_of_val`](size-of-val-function.md), [`align_of`](align-of-and-align-of-val.md#align_of), [`align_of_val`](align-of-and-align-of-val.md#align_of_val), and [`offset_of`](offset-of-macro.md)
  give information about the representation of values in memory.

* [`discriminant`](discriminant-function.md)
  allows comparing the variants of [`enum`](../../std/keywords/enum-keyword.md) values while ignoring their fields.

* [`forget`](forget-and-forget-unsized.md) and [`ManuallyDrop`](manually-drop-struct/manually-drop-struct.md)
  prevent destructors from running, which is used in certain kinds of ownership transfer.
  [`needs_drop`](needs-drop-function.md)
  tells you whether a type’s destructor even does anything.

* [`transmute`](../intrinsics/transmute/transmute-function.md), [`transmute_copy`](transmute-copy-function.md), and [`MaybeUninit`](maybe-uninit-union/maybe-uninit-union.md)
  convert and construct values in [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) ways.

See also the [`alloc`](../../std/alloc/alloc-module.md) and [`ptr`](../ptr/ptr-module-validity-and-alignment.md) modules for more primitive operations on memory.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs).
