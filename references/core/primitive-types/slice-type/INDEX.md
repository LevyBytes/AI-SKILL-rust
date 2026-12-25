# Primitive type `slice`: `[T]`

- Open when code fetches elements by index, from either end, as fixed-size arrays, or several mutable ones at once. [`slice`: reading and borrowing single elements](element-access/INDEX.md).
- Open when processing a slice in groups of elements: fixed-size blocks, overlapping windows, runs of related elements or arrays. [`slice`: iterating over chunks and windows](chunks-and-windows/INDEX.md).
- Open when cutting a slice at an index, at matching elements, or by taking elements off one end. [`slice`: splitting into parts](splitting/INDEX.md).
- Open when looking for an element or its position, testing how a slice begins or ends, or removing a prefix or suffix. [`slice`: searching, prefixes and suffixes](searching/INDEX.md).
- Open when putting a slice in order without allocating, sorting only part of it, finding the nth element, or checking that it is sorted. [`slice`: sorting and selecting in place](sorting/INDEX.md).
- Open when swapping, reversing, rotating or shifting elements in place, or moving repeated ones to the end. [`slice`: moving elements within the slice](rearranging/INDEX.md).
- Open when overwriting a slice with one value, with generated values, or with elements from another slice or another place in the same one. [`slice`: filling and copying](filling-and-copying/INDEX.md).
- Open when getting a pointer or an array reference from a slice, or viewing its memory as another element type. [`slice`: raw pointers, arrays and views as another type](views-and-pointers/INDEX.md).
- Open when bytes hold text: testing for ASCII, changing case, trimming or splitting at whitespace, escaping, or finding valid UTF-8. [`[u8]` slices as ASCII and UTF-8 text](ascii-and-utf8/INDEX.md).
- Open when writing into, reading from or dropping a slice whose elements may be uninitialized. [`[MaybeUninit<T>]` slices](maybe-uninit/INDEX.md).
- Open when asking whether a slice implements a trait, or how comparison, indexing, `Default`, `Write` or `TryFrom` behave for slices. [`slice`: trait implementations](trait-impls/INDEX.md).
- Open when taking a slice of a `Vec` or array, using empty subranges, or asking why `&[T]` is twice the size of a pointer. [Primitive type `slice`: a view of a pointer and a length](slice-type.md).
- Open when a loop reads or changes every element of a slice, or when asking what type `for` yields over `&[T]` and `&mut [T]`. [`slice`: iterating with `for`, `iter` and `iter_mut`](iterating-with-iter-and-iter-mut.md).
- Open when code needs the number of elements in a slice or must handle a slice without elements. [`slice`: `len` and `is_empty`](len-and-is-empty.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
