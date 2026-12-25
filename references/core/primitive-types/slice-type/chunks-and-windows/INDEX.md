# `slice`: iterating over chunks and windows

- Open when comparing neighboring elements or computing a moving value over overlapping groups. [`slice`: `windows` and `array_windows`](windows-and-array-windows.md).
- Open when walking a slice in blocks from the front where the last block may be shorter. [`slice`: `chunks` and `chunks_mut`](chunks-and-chunks-mut.md).
- Open when every block must have the full size, with leftover elements handled apart, or when the loop should optimize better. [`slice`: `chunks_exact` and `chunks_exact_mut`](chunks-exact-and-chunks-exact-mut.md).
- Open when unsafe code views a slice as `N`-element arrays and has proved that the length is a multiple of `N`. [`slice`: `as_chunks_unchecked` and `as_chunks_unchecked_mut`](as-chunks-unchecked-and-as-chunks-unchecked-mut.md).
- Open when viewing a slice as `N`-element arrays from the front plus a remainder, with `N` known at compile time. [`slice`: `as_chunks` and `as_chunks_mut`](as-chunks-and-as-chunks-mut.md).
- Open when viewing a slice as `N`-element arrays aligned to its end, with the remainder in front. [`slice`: `as_rchunks` and `as_rchunks_mut`](as-rchunks-and-as-rchunks-mut.md).
- Open when walking a slice in blocks from the back where the first elements may form the shorter block. [`slice`: `rchunks` and `rchunks_mut`](rchunks-and-rchunks-mut.md).
- Open when walking a slice in full-size blocks from the back, with leftover elements at the front handled apart. [`slice`: `rchunks_exact` and `rchunks_exact_mut`](rchunks-exact-and-rchunks-exact-mut.md).
- Open when grouping consecutive elements into runs by a predicate over each neighboring pair. [`slice`: `chunk_by` and `chunk_by_mut`](chunk-by-and-chunk-by-mut.md).
- Open when turning a slice of arrays back into one flat slice of elements without copying. [`slice`: `as_flattened` and `as_flattened_mut`](as-flattened-and-as-flattened-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
