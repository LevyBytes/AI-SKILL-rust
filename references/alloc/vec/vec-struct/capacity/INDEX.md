# `Vec`: capacity

- Open when it is unclear why a push can be slow, how capacity differs from length, or when a vector reallocates. [`Vec`: capacity, length and reallocation](capacity-and-reallocation.md).
- Open when code asks how many elements a vector can hold before it reallocates. [`Vec`: `capacity`](capacity.md).
- Open when a vector should allocate once before many pushes, or when choosing between amortized and exact growth. [`Vec`: reserving capacity with `reserve` and `reserve_exact`](reserve-and-reserve-exact.md).
- Open when running out of memory while a vector grows must return a `TryReserveError` instead of aborting. [`Vec`: fallible reservation with `try_reserve` and `try_reserve_exact`](try-reserve-and-try-reserve-exact.md).
- Open when a vector holds more memory than its elements need, and all of the excess or all above a lower bound should go. [`Vec`: releasing capacity with `shrink_to_fit` and `shrink_to`](shrink-to-fit-and-shrink-to.md).
- Open when excess memory of a vector is released and an allocator failure must be reported as an error. [`Vec`: fallible shrinking with `try_shrink_to_fit` and `try_shrink_to`](try-shrink-to-fit-and-try-shrink-to.md).
- Open when one vector's allocation should be reused for items of another type or lifetime with the same size and alignment. [`Vec`: `recycle`](recycle.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
