# `Box`, `Rc` and the size of values

- Open when Clippy reports `clippy::box_collection`, which flags the type `Box<T>` where `T` is a collection such as `Vec`. [`clippy::box_collection` (perf)](box-collection-lint.md).
- Open when Clippy reports `clippy::vec_box`, which flags `Vec<Box<T>>` where `T` is `Sized`. [`clippy::vec_box` (complexity)](vec-box-lint.md).
- Open when Clippy reports `clippy::redundant_allocation`, which flags nested pointers such as `Rc<&T>` or `Box<&T>` that allocate without need. [`clippy::redundant_allocation` (perf)](redundant-allocation-lint.md).
- Open when Clippy reports `clippy::borrowed_box`, which flags the type `&Box<T>`, where `&T` would do. [`clippy::borrowed_box` (complexity)](borrowed-box-lint.md).
- Open when Clippy reports `clippy::boxed_local`, which flags a `Box<T>` where an unboxed `T` would work. [`clippy::boxed_local` (perf)](boxed-local-lint.md).
- Open when Clippy reports `clippy::unnecessary_box_returns`, which flags functions that return a `Box<T>` where `T` is `Sized`. [`clippy::unnecessary_box_returns` (pedantic)](unnecessary-box-returns-lint.md).
- Open when Clippy reports `clippy::box_default`, which flags `Box::new(Default::default())`, which can be written as `Box::default()`. [`clippy::box_default` (style)](box-default-lint.md).
- Open when Clippy reports `clippy::replace_box`, which flags assignments of `Default::default()` or `Box::new(value)` to a place of type `Box<T>`. [`clippy::replace_box` (perf)](replace-box-lint.md).
- Open when Clippy reports `clippy::rc_buffer`, which flags `Rc<T>` and `Arc<T>` when `T` is a mutable buffer type such as `String` or `Vec`. [`clippy::rc_buffer` (restriction)](rc-buffer-lint.md).
- Open when Clippy reports `clippy::large_stack_arrays`, which flags local arrays that may be too large. [`clippy::large_stack_arrays` (pedantic)](large-stack-arrays-lint.md).
- Open when Clippy reports `clippy::large_stack_frames`, which flags functions that use a lot of stack space, for example by building or copying large types. [`clippy::large_stack_frames` (nursery)](large-stack-frames-lint.md).
- Open when Clippy reports `clippy::size_of_ref`, which flags `size_of_val()` on a reference to a reference, which measures the reference. [`clippy::size_of_ref` (suspicious)](size-of-ref-lint.md).
- Open when Clippy reports `clippy::manual_slice_size_calculation`, which flags `a.len() * size_of::<T>()` for a slice, where `size_of_val(a)` would do. [`clippy::manual_slice_size_calculation` (complexity)](manual-slice-size-calculation-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
