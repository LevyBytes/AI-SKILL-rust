# `Vec`: raw parts and pointers

- Open when unsafe code rebuilds a vector from a `*mut T`, a length and a capacity. [`Vec`: `from_raw_parts`](from-raw-parts.md).
- Open when unsafe code rebuilds a vector from a `NonNull<T>`, a length and a capacity. [`Vec`: `from_parts`](from-parts.md).
- Open when code needs the pointer, length and capacity of a vector and takes over freeing its memory. [`Vec`: taking a vector apart with `into_raw_parts` and `into_parts`](into-raw-parts-and-into-parts.md).
- Open when unsafe code rebuilds a vector from a `*mut T`, a length, a capacity and an allocator. [`Vec`: `from_raw_parts_in`](from-raw-parts-in.md).
- Open when a vector is rebuilt from a `NonNull` pointer, a length, a capacity and the allocator that owns the memory. [`Vec`: `from_parts_in`](from-parts-in.md).
- Open when a vector in a custom allocator is split into its pointer, length, capacity and allocator. [`Vec`: taking a vector apart with `into_raw_parts_with_allocator` and `into_parts_with_allocator`](into-raw-parts-with-allocator-and-into-parts.md).
- Open when unsafe or foreign code reads a vector's elements through a `*const T`. [`Vec`: `as_ptr`](as-ptr.md).
- Open when unsafe or foreign code writes a vector's elements through a `*mut T`. [`Vec`: `as_mut_ptr`](as-mut-ptr.md).
- Open when unsafe code needs the start of a vector's buffer as a `NonNull<T>`. [`Vec`: `as_non_null`](as-non-null.md).
- Open when elements were initialized through a pointer or a foreign call and the vector's length must be corrected by hand. [`Vec`: `set_len`](set-len.md).
- Open when allocated but unused slots are filled as `MaybeUninit<T>` before `set_len`. [`Vec`: writing into spare capacity with `spare_capacity_mut` and `split_at_spare_mut`](spare-capacity-mut-and-split-at-spare-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
