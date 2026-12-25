# `std::cell::Cell` struct and its methods

- Open when a field of an immutable struct must change, or its layout compared with the inner type matters. [`std::cell::Cell` struct](cell-struct.md).
- Open when wrapping a value so that it can change through a shared reference. [`Cell`: creating with `new`, `Default` and `From`](new-default-and-from.md).
- Open when reading a `Copy` value from a shared cell, storing a new one, or changing it with a closure. [`Cell`: `get`, `set` and `update`](get-set-and-update.md).
- Open when two shared cells must exchange contents, and overlapping cells would panic. [`Cell`: `swap`](swap.md).
- Open when a non-`Copy` value must leave a shared cell while a new or default value takes its place. [`Cell`: moving the value out with `replace` and `take`](replace-and-take.md).
- Open when the wrapper is no longer needed and its contents are wanted by ownership. [`Cell`: `into_inner`](into-inner.md).
- Open when unsafe code or FFI needs a `*mut T` to the contents. [`Cell`: `as_ptr`](as-ptr.md).
- Open when the cell itself is held by `&mut`, so its contents can be changed directly. [`Cell`: `get_mut`](get-mut.md).
- Open when an exclusive reference should become a shared one through which the value can still change. [`Cell`: `from_mut`](from-mut.md).
- Open when elements of a slice or array inside one cell must be changed separately through shared references. [`Cell`: `as_slice_of_cells` and `as_array_of_cells`](as-slice-of-cells-and-as-array-of-cells.md).
- Open when the contents are not `Copy` and it must be shown that cloning them inside the cell is sound. [`Cell`: `get_cloned` and the `CloneFromCell` trait](get-cloned-and-clone-from-cell.md).
- Open when a bound, comparison or coercion on a cell must be checked. [Traits implemented by `Cell`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
