# `std::cell::RefMut` struct and its methods

- Open when naming the guard type that `RefCell::borrow_mut` returns. [`std::cell::RefMut` struct](ref-mut-struct.md).
- Open when a function should return a mutable guard for one field or enum payload instead of the whole borrowed value. [`RefMut`: `map`](map.md).
- Open when the mutably borrowed part may be missing, and the closure answers with `None` or an error. [`RefMut`: `filter_map` and `try_map`](filter-map-and-try-map.md).
- Open when two disjoint parts of one mutably borrowed value need their own guards at the same time. [`RefMut`: `map_split`](map-split.md).
- Open when a plain `&mut` must outlive its guard and the cell may stay mutably borrowed for good. [`RefMut`: `leak`](leak.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
