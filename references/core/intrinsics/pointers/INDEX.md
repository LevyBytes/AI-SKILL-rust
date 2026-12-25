# Pointer intrinsics

- Open when tracing `ptr::add` or `ptr::offset`, where leaving the allocation is undefined behavior. [`std::intrinsics::offset`: in-bounds pointer arithmetic](offset-function.md).
- Open when tracing `wrapping_offset`, where the pointer may leave its allocation as long as it is not read. [`std::intrinsics::arith_offset`: wrapping pointer arithmetic](arith-offset-function.md).
- Open when tracing how `get_unchecked` on a slice reaches one element. [`std::intrinsics::slice_get_unchecked`: element access without a bounds check](slice-get-unchecked-function.md).
- Open when tag bits are stripped from a pointer or it is rounded down, which `pointer::mask` does in ordinary code. [`std::intrinsics::ptr_mask`: clearing address bits](ptr-mask-function.md).
- Open when the intrinsics that count the elements between two pointers turn up behind `offset_from`. [Pointer distance intrinsics: `ptr_offset_from` and `ptr_offset_from_unsigned`](ptr-offset-from-and-ptr-offset-from-unsigned.md).
- Open when a const function compares addresses and must handle equal, unequal and unknown as three results. [`std::intrinsics::ptr_guaranteed_cmp`: comparing pointers at compile time](ptr-guaranteed-cmp-function.md).
- Open when a pointer is assembled from an address and metadata, or its length or vtable is read back, as in `ptr::from_raw_parts`. [Wide pointer intrinsics: `aggregate_raw_ptr` and `ptr_metadata`](aggregate-raw-ptr-and-ptr-metadata.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
