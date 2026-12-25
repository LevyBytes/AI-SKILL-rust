# References, borrows and dereferences

- Open when Clippy reports `clippy::needless_borrow`, which flags a `&` that the compiler dereferences again at once. [`clippy::needless_borrow` (style)](needless-borrow-lint.md).
- Open when Clippy reports `clippy::needless_borrows_for_generic_args`, which flags a `&` on a generic argument where the value itself could be passed. [`clippy::needless_borrows_for_generic_args` (style)](needless-borrows-for-generic-args-lint.md).
- Open when Clippy reports `clippy::explicit_auto_deref`, which flags explicit dereferences that auto-deref would cover. [`clippy::explicit_auto_deref` (complexity)](explicit-auto-deref-lint.md).
- Open when Clippy reports `clippy::explicit_deref_methods`, which flags explicit `deref()` or `deref_mut()` method calls. [`clippy::explicit_deref_methods` (pedantic)](explicit-deref-methods-lint.md).
- Open when Clippy reports `clippy::borrow_deref_ref`, which flags `&*(&T)`, a reborrow of a shared reference that changes nothing. [`clippy::borrow_deref_ref` (complexity)](borrow-deref-ref-lint.md).
- Open when Clippy reports `clippy::deref_addrof`, which flags `*&` and `*&mut` in expressions, where the value itself would do. [`clippy::deref_addrof` (complexity)](deref-addrof-lint.md).
- Open when Clippy reports `clippy::deref_by_slicing`, which flags full-range slicing such as `&vec[..]` that only dereferences the value. [`clippy::deref_by_slicing` (restriction)](deref-by-slicing-lint.md).
- Open when Clippy reports `clippy::useless_asref`, which flags `.as_ref()` or `.as_mut()` where the types before and after the call are the same. [`clippy::useless_asref` (complexity)](useless-asref-lint.md).
- Open when Clippy reports `clippy::unnecessary_mut_passed`, which flags `&mut x` passed to a function that only needs `&x`. [`clippy::unnecessary_mut_passed` (style)](unnecessary-mut-passed-lint.md).
- Open when Clippy reports `clippy::mut_mut`, which flags double mutable references such as `&mut &mut 1`, usually a typo or a misunderstanding. [`clippy::mut_mut` (pedantic)](mut-mut-lint.md).
- Open when Clippy reports `clippy::mut_from_ref`, which flags functions that take a shared reference and return a mutable one. [`clippy::mut_from_ref` (correctness)](mut-from-ref-lint.md).
- Open when Clippy reports `clippy::uninhabited_references`, which flags references to types without values, such as `!`, that are dereferenced or returned. [`clippy::uninhabited_references` (nursery)](uninhabited-references-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
