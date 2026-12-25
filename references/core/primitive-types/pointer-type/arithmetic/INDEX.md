# `pointer`: arithmetic and distances

- Open when moving a `*const T` inside its allocation by a signed `isize` count that may be negative. [`*const T`: `offset` and `byte_offset`](offset-and-byte-offset-on-const-pointers.md).
- Open when moving a `*const T` by a signed count where it may leave its allocation before it is used. [`*const T`: `wrapping_offset` and `wrapping_byte_offset`](wrapping-offset-and-wrapping-byte-offset-on-const.md).
- Open when counting the elements between a `*const T` and another pointer into the same allocation as an `isize`. [`*const T`: `offset_from`](offset-from-on-const-pointers.md).
- Open when measuring the signed distance in bytes between two pointers into the same allocation. [`pointer`: `byte_offset_from` on `*const T` and `*mut T`](byte-offset-from.md).
- Open when counting the elements or bytes between a `*const T` and an earlier pointer as a `usize`. [`*const T`: `offset_from_unsigned` and `byte_offset_from_unsigned`](offset-from-unsigned-on-const-pointers.md).
- Open when advancing a `*const T` forward inside its allocation by a `usize` count of elements or bytes. [`*const T`: `add` and `byte_add`](add-and-byte-add-on-const-pointers.md).
- Open when moving a `*const T` back inside its allocation by a `usize` count of elements or bytes. [`*const T`: `sub` and `byte_sub`](sub-and-byte-sub-on-const-pointers.md).
- Open when advancing a `*const T` that may leave its allocation, where only the use of the result can be unsafe. [`*const T`: `wrapping_add` and `wrapping_byte_add`](wrapping-add-and-wrapping-byte-add-on-const.md).
- Open when moving a `*const T` back where it may leave its allocation, and only the use of the result can be unsafe. [`*const T`: `wrapping_sub` and `wrapping_byte_sub`](wrapping-sub-and-wrapping-byte-sub-on-const.md).
- Open when moving a `*mut T` inside its allocation by a signed `isize` count that may be negative. [`*mut T`: `offset` and `byte_offset`](offset-and-byte-offset-on-mut-pointers.md).
- Open when moving a `*mut T` by a signed count where it may leave its allocation before it is used. [`*mut T`: `wrapping_offset` and `wrapping_byte_offset`](wrapping-offset-and-wrapping-byte-offset-on-mut.md).
- Open when counting the elements between a `*mut T` and another pointer into the same allocation as an `isize`. [`*mut T`: `offset_from`](offset-from-on-mut-pointers.md).
- Open when counting the elements or bytes between a `*mut T` and an earlier pointer as a `usize`. [`*mut T`: `offset_from_unsigned` and `byte_offset_from_unsigned`](offset-from-unsigned-on-mut-pointers.md).
- Open when advancing a `*mut T` forward inside its allocation by a `usize` count of elements or bytes. [`*mut T`: `add` and `byte_add`](add-and-byte-add-on-mut-pointers.md).
- Open when moving a `*mut T` back inside its allocation by a `usize` count of elements or bytes. [`*mut T`: `sub` and `byte_sub`](sub-and-byte-sub-on-mut-pointers.md).
- Open when advancing a `*mut T` that may leave its allocation, where only the use of the result can be unsafe. [`*mut T`: `wrapping_add` and `wrapping_byte_add`](wrapping-add-and-wrapping-byte-add-on-mut.md).
- Open when moving a `*mut T` back where it may leave its allocation, and only the use of the result can be unsafe. [`*mut T`: `wrapping_sub` and `wrapping_byte_sub`](wrapping-sub-and-wrapping-byte-sub-on-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
