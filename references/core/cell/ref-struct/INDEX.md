# `std::cell::Ref` struct and its methods

- Open when naming the guard type that `RefCell::borrow` returns. [`std::cell::Ref` struct](ref-struct.md).
- Open when a second shared guard for the same `RefCell` borrow is needed and method syntax would clone the contents instead. [`Ref`: `clone`](clone.md).
- Open when a function should return a shared guard for one field instead of the whole borrowed value. [`Ref`: `map`](map.md).
- Open when the borrowed part may be missing, and the closure answers with `None` or an error. [`Ref`: `filter_map` and `try_map`](filter-map-and-try-map.md).
- Open when two parts of one borrowed value need separate shared guards. [`Ref`: `map_split`](map-split.md).
- Open when a plain `&T` must outlive its guard and the cell may never be mutably borrowed again. [`Ref`: `leak`](leak.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
