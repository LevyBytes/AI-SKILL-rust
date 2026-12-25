# `mem::transmute`

- Open when Clippy reports `clippy::useless_transmute`, which flags transmutes to the same type and transmutes that a cast could replace. [`clippy::useless_transmute` (complexity)](useless-transmute-lint.md).
- Open when Clippy reports `clippy::transmutes_expressible_as_ptr_casts`, which flags transmutes that could be a pointer cast. [`clippy::transmutes_expressible_as_ptr_casts` (complexity)](transmutes-expressible-as-ptr-casts-lint.md).
- Open when Clippy reports `clippy::crosspointer_transmute`, which flags transmutes between a type `T` and `*T`. [`clippy::crosspointer_transmute` (suspicious)](crosspointer-transmute-lint.md).
- Open when Clippy reports `clippy::transmute_ptr_to_ref`, which flags transmutes from a pointer to a reference, where `&*p` would do. [`clippy::transmute_ptr_to_ref` (complexity)](transmute-ptr-to-ref-lint.md).
- Open when Clippy reports `clippy::transmute_ptr_to_ptr`, which flags transmutes between pointers or between references, where a cast would do. [`clippy::transmute_ptr_to_ptr` (pedantic)](transmute-ptr-to-ptr-lint.md).
- Open when Clippy reports `clippy::transmute_int_to_bool`, which flags transmutes from an integer to a `bool`, where `x != 0` would do. [`clippy::transmute_int_to_bool` (complexity)](transmute-int-to-bool-lint.md).
- Open when Clippy reports `clippy::transmute_int_to_non_zero`, which flags transmutes from `T` to `NonZero<T>`, where `new_unchecked` would do. [`clippy::transmute_int_to_non_zero` (complexity)](transmute-int-to-non-zero-lint.md).
- Open when Clippy reports `clippy::transmute_bytes_to_str`, which flags transmutes from `&[u8]` to `&str`. [`clippy::transmute_bytes_to_str` (complexity)](transmute-bytes-to-str-lint.md).
- Open when Clippy reports `clippy::missing_transmute_annotations`, which flags a `transmute` whose source and target types are not written out. [`clippy::missing_transmute_annotations` (suspicious)](missing-transmute-annotations-lint.md).
- Open when Clippy reports `clippy::wrong_transmute`, which flags transmutes that can't ever be correct on any architecture. [`clippy::wrong_transmute` (correctness)](wrong-transmute-lint.md).
- Open when Clippy reports `clippy::eager_transmute`, which flags a transmute that runs whether or not the validity check before it passes, for example inside `bool::then_some`. [`clippy::eager_transmute` (correctness)](eager-transmute-lint.md).
- Open when Clippy reports `clippy::transmuting_null`, which flags transmutes of a null pointer, which are undefined behavior. [`clippy::transmuting_null` (correctness)](transmuting-null-lint.md).
- Open when Clippy reports `clippy::transmute_null_to_fn`, which flags null function pointer creation through transmute. [`clippy::transmute_null_to_fn` (correctness)](transmute-null-to-fn-lint.md).
- Open when Clippy reports `clippy::unsound_collection_transmute`, which flags transmutes between collections whose types have different ABI, size or alignment. [`clippy::unsound_collection_transmute` (correctness)](unsound-collection-transmute-lint.md).
- Open when Clippy reports `clippy::transmute_undefined_repr`, which flags transmutes between types whose layout Rust does not define. [`clippy::transmute_undefined_repr` (nursery)](transmute-undefined-repr-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
