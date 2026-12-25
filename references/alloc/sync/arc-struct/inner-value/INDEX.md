# `Arc`: changing or taking the inner value

- Open when the last owner wants the value itself and should keep the `Arc` when others still share it. [`Arc`: `try_unwrap`](try-unwrap.md).
- Open when the last owner wants the value itself and the `Arc` may be dropped when others still share it. [`Arc`: `into_inner`](into-inner.md).
- Open when a closure, possibly fallible, computes a new shared value from the old one and may reuse the allocation. [`Arc`: transforming the value with `map` and `try_map`](map-and-try-map.md).
- Open when a shared value is changed copy-on-write, cloning it when others still point to it. [`Arc`: `make_mut`](make-mut.md).
- Open when code needs an owned value and accepts a clone when the pointer is shared. [`Arc`: `unwrap_or_clone`](unwrap-or-clone.md).
- Open when a shared value is changed only if nobody else points to it. [`Arc`: `get_mut`](get-mut.md).
- Open when unsafe code changes a shared value without checking for other pointers. [`Arc`: `get_mut_unchecked`](get-mut-unchecked.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
