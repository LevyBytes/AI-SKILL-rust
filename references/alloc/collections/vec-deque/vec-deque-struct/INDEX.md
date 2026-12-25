# `std::collections::VecDeque` struct, with its methods and its trait implementations

- Open when a queue needs cheap insertion and removal at both ends as well as indexing. [`std::collections::VecDeque` struct and its module](vec-deque-struct.md).
- Open when a new deque is created: empty, preallocated, in a custom allocator, or from a vector or array. [`VecDeque`: construction](construction/INDEX.md).
- Open when elements of a deque are read or changed: by index, at the ends, in a loop or as slices. [`VecDeque`: accessing elements](accessing-elements/INDEX.md).
- Open when a deque grows: at either end, in the middle, from an iterator or to a given length. [`VecDeque`: adding elements](adding-elements/INDEX.md).
- Open when a deque gives up elements: at either end, by position, by range, by a test or all at once. [`VecDeque`: removing elements](removing-elements/INDEX.md).
- Open when `VecDeque` code manages allocation: reserving, reading or shrinking capacity. [`VecDeque`: capacity](capacity/INDEX.md).
- Open when a value or a boundary is looked for in a deque, sorted or not. [`VecDeque`: searching](searching/INDEX.md).
- Open when two elements of a deque exchange their places. [`VecDeque`: `swap`](swap.md).
- Open when code asks how many elements a deque holds, or whether it holds any. [`VecDeque`: counting elements with `len` and `is_empty`](len-and-is-empty.md).
- Open when elements move from one end to the other by a number of places. [`VecDeque`: rotating with `rotate_left` and `rotate_right`](rotate-left-and-rotate-right.md).
- Open when bytes are written to the back of a deque and read from its front. [`VecDeque<u8>`: I/O through `Read`, `BufRead` and `Write`](read-buf-read-and-write-for-byte-deques.md).
- Open when a bound, operator or comparison needs `VecDeque` to implement a trait such as `Index`, `PartialEq<Vec<U>>`, `Hash` or `Extend`. [Traits implemented by `VecDeque`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
