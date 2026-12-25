# `pointer`: casting to other pointer types

- Open when viewing the same address as another type, with or without a check that it is aligned for that type. [`pointer`: `cast` and `try_cast_aligned`](cast-and-try-cast-aligned.md).
- Open when a `*const` pointer should keep its address but take the length or vtable of another wide pointer. [`*const T`: `with_metadata_of`](with-metadata-of-on-const-pointers.md).
- Open when converting between `*const T` and `*mut T` without risk of changing the pointee type. [`pointer`: `cast_mut` and `cast_const`](cast-mut-and-cast-const.md).
- Open when separating a wide pointer into its thin data pointer and its length or vtable. [`pointer`: `to_raw_parts` on `*const T` and `*mut T`](to-raw-parts.md).
- Open when converting between a pointer to `T` and a pointer to `MaybeUninit<T>`. [`pointer`: `cast_uninit` and `cast_init`](cast-uninit-and-cast-init.md).
- Open when a `*mut` pointer should keep its address but take the length or vtable of another wide pointer. [`*mut T`: `with_metadata_of`](with-metadata-of-on-mut-pointers.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
