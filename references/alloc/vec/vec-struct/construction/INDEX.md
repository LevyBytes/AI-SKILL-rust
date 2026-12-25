# `Vec`: construction

- Open when a vector starts without elements and should not allocate until the first push. [`Vec`: creating an empty vector with `new` and `Default`](new-and-default.md).
- Open when the number of elements is known up front, or a failed allocation should return an error. [`Vec`: preallocating with `with_capacity` and `try_with_capacity`](with-capacity-and-try-with-capacity.md).
- Open when each element of a new vector is computed from its index by a closure. [`Vec`: `from_fn`](from-fn.md).
- Open when a vector backed by a given allocator should have room for a known number of elements. [`Vec`: preallocating in a custom allocator with `with_capacity_in` and `try_with_capacity_in`](with-capacity-in-and-try-with-capacity-in.md).
- Open when an empty vector should take its memory from an allocator other than the global one, or code needs the allocator it holds. [`Vec`: using a custom allocator with `new_in` and `allocator`](new-in-and-allocator.md).
- Open when a vector is duplicated, or overwritten with another vector's contents while its allocation is reused. [`Vec`: copying with `Clone` and `clone_from`](impl-clone.md).
- Open when `collect` gathers items into a vector, or the collected vector keeps more memory than it needs. [`Vec`: collecting an iterator with `FromIterator`](impl-from-iterator.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
