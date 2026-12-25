# `pointer`: null checks and references from pointers

- Open when checking a pointer from C or an allocator before use, or in a `const` context where the answer may be unknown. [`pointer`: `is_null` on `*const T` and `*mut T`](is-null.md).
- Open when turning a `*const T` that may be null into an `Option<&T>`. [`*const T`: `as_ref`](as-ref-on-const-pointers.md).
- Open when turning a pointer already known to be non-null into a reference without an `Option`. [`pointer`: `as_ref_unchecked` and `as_mut_unchecked`](as-ref-unchecked-and-as-mut-unchecked.md).
- Open when borrowing memory behind a pointer that may not be initialized as `Option<&MaybeUninit<T>>`. [`pointer`: `as_uninit_ref` on `*const T` and `*mut T`](as-uninit-ref.md).
- Open when turning a `*mut T` that may be null into an `Option<&T>` for reading only. [`*mut T`: `as_ref`](as-ref-on-mut-pointers.md).
- Open when turning a `*mut T` that may be null into an `Option<&mut T>`, or checking when that is sound. [`*mut T`: `as_mut`](as-mut.md).
- Open when borrowing memory that is still to be initialized as `Option<&mut MaybeUninit<T>>`. [`*mut T`: `as_uninit_mut`](as-uninit-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
