# `pointer`: reading, writing and copying memory

- Open when copying a value out of memory behind a pointer, including from a packed or unaligned address. [`pointer`: `read` and `read_unaligned`](read-and-read-unaligned.md).
- Open when accessing I/O memory, where the compiler must not leave out or reorder the access. [`pointer`: `read_volatile` and `write_volatile`](read-volatile-and-write-volatile.md).
- Open when copying `count` elements between two pointers whose regions may overlap. [`pointer`: `copy_to` and `copy_from`](copy-to-and-copy-from.md).
- Open when copying `count` elements between two pointers whose regions are known not to overlap. [`pointer`: `copy_to_nonoverlapping` and `copy_from_nonoverlapping`](copy-to-and-copy-from-nonoverlapping.md).
- Open when running the destructor of a value that is stored behind a raw pointer. [`*mut T`: `drop_in_place`](drop-in-place.md).
- Open when storing a value through a pointer without dropping the old one, for example into uninitialized memory. [`*mut T`: `write` and `write_unaligned`](write-and-write-unaligned.md).
- Open when setting every byte of a memory region to one value, as `memset` does. [`*mut T`: `write_bytes`](write-bytes.md).
- Open when exchanging a value behind a pointer with a new one or with the value at another location, without a drop. [`*mut T`: `replace` and `swap`](replace-and-swap.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
