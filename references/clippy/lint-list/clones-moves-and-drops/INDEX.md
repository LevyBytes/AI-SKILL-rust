# Cloning, copying, taking and dropping values

- Open when Clippy reports `clippy::clone_on_copy`, which flags `.clone()` on a value such as `42u64` whose type is `Copy`. [`clippy::clone_on_copy` (complexity)](clone-on-copy-lint.md).
- Open when Clippy reports `clippy::redundant_clone`, which flags a `clone()` of a value that is dropped without further use. [`clippy::redundant_clone` (nursery)](redundant-clone-lint.md).
- Open when Clippy reports `clippy::clone_on_ref_ptr`, which flags `foo.clone()` on an `Rc`, `Arc` or `Weak`, where `Rc::clone(&foo)` shows that only the pointer is cloned. [`clippy::clone_on_ref_ptr` (restriction)](clone-on-ref-ptr-lint.md).
- Open when Clippy reports `clippy::implicit_clone`, which flags `_.to_owned()`, `vec.to_vec()`, or similar when calling `_.clone()` would be clearer. [`clippy::implicit_clone` (pedantic)](implicit-clone-lint.md).
- Open when Clippy reports `clippy::cloned_instead_of_copied`, which flags `cloned()` on an `Iterator` or `Option` where `copied()` could be used instead. [`clippy::cloned_instead_of_copied` (pedantic)](cloned-instead-of-copied-lint.md).
- Open when Clippy reports `clippy::map_clone`, which flags `map(|x| x.clone())` and `map(|x| *x)` on an iterator or `Option`, where `cloned()` or `copied()` would do. [`clippy::map_clone` (style)](map-clone-lint.md).
- Open when Clippy reports `clippy::cloned_ref_to_slice_refs`, which flags a slice reference built from a cloned value, such as `&[f.clone()]`. [`clippy::cloned_ref_to_slice_refs` (perf)](cloned-ref-to-slice-refs-lint.md).
- Open when Clippy reports `clippy::assigning_clones`, which flags `foo = bar.clone();` where `clone_from` could reuse the old value. [`clippy::assigning_clones` (pedantic)](assigning-clones-lint.md).
- Open when Clippy reports `clippy::unnecessary_to_owned`, which flags `to_owned` and similar calls whose owned result is not needed. [`clippy::unnecessary_to_owned` (perf)](unnecessary-to-owned-lint.md).
- Open when Clippy reports `clippy::suspicious_to_owned`, which flags `to_owned()` on a `Cow`, which clones the `Cow` and not its content. [`clippy::suspicious_to_owned` (suspicious)](suspicious-to-owned-lint.md).
- Open when Clippy reports `clippy::owned_cow`, which flags a `Cow` over an owned type, such as `Cow<'_, String>` instead of `Cow<'_, str>`. [`clippy::owned_cow` (style)](owned-cow-lint.md).
- Open when Clippy reports `clippy::manual_take`, which flags a value read and then reset to its default by hand, where `std::mem::take` would do. [`clippy::manual_take` (complexity)](manual-take-lint.md).
- Open when Clippy reports `clippy::mem_replace_with_default`, which flags `std::mem::replace` with a default value, where `std::mem::take` would do. [`clippy::mem_replace_with_default` (style)](mem-replace-with-default-lint.md).
- Open when Clippy reports `clippy::drop_non_drop`, which flags calls to `std::mem::drop` with a value that does not implement `Drop`. [`clippy::drop_non_drop` (suspicious)](drop-non-drop-lint.md).
- Open when Clippy reports `clippy::forget_non_drop`, which flags calls to `std::mem::forget` with a value that does not implement `Drop`. [`clippy::forget_non_drop` (suspicious)](forget-non-drop-lint.md).
- Open when Clippy reports `clippy::mem_forget`, which flags `std::mem::forget(t)` on a value whose `Drop` would then never run. [`clippy::mem_forget` (restriction)](mem-forget-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
