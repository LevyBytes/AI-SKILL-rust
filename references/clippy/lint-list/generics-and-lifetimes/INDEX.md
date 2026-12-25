# Type parameters, trait bounds and lifetimes

- Open when Clippy reports `clippy::needless_lifetimes`, which flags lifetime annotations which can be removed by relying on lifetime elision. [`clippy::needless_lifetimes` (complexity)](needless-lifetimes-lint.md).
- Open when Clippy reports `clippy::elidable_lifetime_names`, which flags named lifetimes that `'_` could replace. [`clippy::elidable_lifetime_names` (pedantic)](elidable-lifetime-names-lint.md).
- Open when Clippy reports `clippy::single_char_lifetime_names`, which flags lifetimes whose name is one character long. [`clippy::single_char_lifetime_names` (restriction)](single-char-lifetime-names-lint.md).
- Open when Clippy reports `clippy::extra_unused_lifetimes`, which flags lifetimes in generics that are never used anywhere else. [`clippy::extra_unused_lifetimes` (complexity)](extra-unused-lifetimes-lint.md).
- Open when Clippy reports `clippy::extra_unused_type_parameters`, which flags type parameters in generics that are never used anywhere else. [`clippy::extra_unused_type_parameters` (complexity)](extra-unused-type-parameters-lint.md).
- Open when Clippy reports `clippy::multiple_bound_locations`, which flags a generic parameter with bounds both at its declaration and in the `where` clause. [`clippy::multiple_bound_locations` (style)](multiple-bound-locations-lint.md).
- Open when Clippy reports `clippy::inline_trait_bounds`, which flags trait bounds written next to a type parameter instead of in a `where` clause. [`clippy::inline_trait_bounds` (restriction)](inline-trait-bounds-lint.md).
- Open when Clippy reports `clippy::type_repetition_in_bounds`, which flags `where` clauses that name the same type more than once. [`clippy::type_repetition_in_bounds` (nursery)](type-repetition-in-bounds-lint.md).
- Open when Clippy reports `clippy::trait_duplication_in_bounds`, which flags a trait bound that is written twice, for example at the parameter and in the `where` clause. [`clippy::trait_duplication_in_bounds` (nursery)](trait-duplication-in-bounds-lint.md).
- Open when Clippy reports `clippy::implied_bounds_in_impls`, which flags bounds in a returned `impl Trait` that another bound already implies. [`clippy::implied_bounds_in_impls` (complexity)](implied-bounds-in-impls-lint.md).
- Open when Clippy reports `clippy::needless_maybe_sized`, which flags a `?Sized` bound on a type parameter that another bound already makes `Sized`. [`clippy::needless_maybe_sized` (suspicious)](needless-maybe-sized-lint.md).
- Open when Clippy reports `clippy::impl_trait_in_params`, which flags `impl Trait` as a parameter type, which callers cannot name with `::<>`. [`clippy::impl_trait_in_params` (restriction)](impl-trait-in-params-lint.md).
- Open when Clippy reports `clippy::implicit_hasher`, which flags public functions and `impl` blocks that accept only maps or sets with the default hasher. [`clippy::implicit_hasher` (pedantic)](implicit-hasher-lint.md).
- Open when Clippy reports `clippy::unnecessary_literal_bound`, which flags methods that return a literal as `&str`, where `&'static str` would accept more uses. [`clippy::unnecessary_literal_bound` (pedantic)](unnecessary-literal-bound-lint.md).
- Open when Clippy reports `clippy::builtin_type_shadow`, which flags a generic parameter named like a built-in type, such as `u32`. [`clippy::builtin_type_shadow` (style)](builtin-type-shadow-lint.md).
- Open when Clippy reports `clippy::mismatching_type_param_order`, which flags type parameters of an `impl` that have the names of the type's parameters in another order. [`clippy::mismatching_type_param_order` (pedantic)](mismatching-type-param-order-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
