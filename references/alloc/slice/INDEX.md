# `std::slice` part of `alloc`: slice methods that allocate

- Open when choosing what to use from `std::slice`: utilities for the slice primitive type. [`alloc::slice` module](slice-module.md).
- Open when implementing, calling or bounding on `Concat`: helper trait for `[T]::concat`. [`std::slice::Concat` trait](concat-trait.md).
- Open when implementing, calling or bounding on `Join`: helper trait for `[T]::join`. [`std::slice::Join` trait](join-trait.md).
- Open when a slice is sorted by its elements' own order and equal elements must keep their positions. [`[T]`: `sort`](sort.md).
- Open when a slice is sorted by a closure that compares two elements. [`[T]`: `sort_by`](sort-by.md).
- Open when a slice is sorted by a key that is cheap to compute from each element. [`[T]`: `sort_by_key`](sort-by-key.md).
- Open when a slice is sorted by a key that is expensive to compute, so it should be computed once per element. [`[T]`: `sort_by_cached_key`](sort-by-cached-key.md).
- Open when a borrowed slice should become an owned `Vec`, in the global or a given allocator. [`[T]`: copying into a vector with `to_vec` and `to_vec_in`](to-vec-and-to-vec-in.md).
- Open when a `Box<[T]>` becomes a `Vec<T>` without copying its elements. [`[T]`: `into_vec`](into-vec.md).
- Open when the contents of a slice are repeated a number of times in a new vector. [`[T]`: `repeat`](repeat.md).
- Open when a list of strings or slices is put together into one, with or without a separator. [`[T]`: flattening with `concat`, `join` and the deprecated `connect`](concat-join-and-connect.md).
- Open when bytes need an upper-case or lower-case copy and only the letters A to Z matter. [`[T]`: ASCII case copies with `to_ascii_uppercase` and `to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
