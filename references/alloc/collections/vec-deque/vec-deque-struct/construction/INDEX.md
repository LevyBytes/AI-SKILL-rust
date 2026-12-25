# `VecDeque`: construction

- Open when a double-ended queue starts without elements, with or without room for a known number. [`VecDeque`: creating an empty deque with `new`, `with_capacity`, `try_with_capacity` and `Default`](new-with-capacity-and-default.md).
- Open when a deque should take its memory from an allocator other than the global one. [`VecDeque`: using a custom allocator with `new_in`, `with_capacity_in` and `allocator`](new-in-with-capacity-in-and-allocator.md).
- Open when a deque takes over another deque's contents and may reuse its own allocation. [`VecDeque`: overwriting with `clone_from`](impl-clone.md).
- Open when a vector or array becomes a deque or a deque a vector, and copies or allocations matter. [`VecDeque`: `From` a vector or array, and into a `Vec`](vec-and-array-conversions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
