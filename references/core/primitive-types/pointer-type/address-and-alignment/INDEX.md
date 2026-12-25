# `pointer`: address, provenance and alignment

- Open when comparing, hashing or printing an address as `usize` without exposing the provenance. [`pointer`: `addr` on `*const T` and `*mut T`](addr.md).
- Open when an address goes through an integer and must become a usable pointer again through `with_exposed_provenance`. [`pointer`: `expose_provenance` on `*const T` and `*mut T`](expose-provenance.md).
- Open when changing the address of a pointer, for example to tag it, while it stays valid under strict provenance. [`pointer`: `with_addr` and `map_addr`](with-addr-and-map-addr.md).
- Open when clearing tag bits that are stored in the low bits of a pointer. [`pointer`: `mask` on `*const T` and `*mut T`](mask.md).
- Open when computing how many elements a `*const T` must advance to reach a given alignment. [`*const T`: `align_offset`](align-offset-on-const-pointers.md).
- Open when asserting that a pointer meets the alignment of its own type before a dereference. [`pointer`: `is_aligned` on `*const T` and `*mut T`](is-aligned.md).
- Open when testing a pointer against an alignment chosen at run time instead of that of its type. [`pointer`: `is_aligned_to` on `*const T` and `*mut T`](is-aligned-to.md).
- Open when computing how many elements a `*mut T` must advance to reach a given alignment. [`*mut T`: `align_offset`](align-offset-on-mut-pointers.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
