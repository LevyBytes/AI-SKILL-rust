# Clippy lints with a new name

Clippy reports the old name and applies the setting to the new one. An empty last column means that Clippy's source records no version.

| Old name | Current name | Renamed in |
| --- | --- | --- |
| `clippy::almost_complete_letter_range` | [`clippy::almost_complete_range`](../collections-slices-and-ranges/almost-complete-range-lint.md) |  |
| `clippy::blacklisted_name` | [`clippy::disallowed_names`](../naming/disallowed-names-lint.md) |  |
| `clippy::block_in_if_condition_expr`, `clippy::block_in_if_condition_stmt`, `clippy::blocks_in_if_conditions` | [`clippy::blocks_in_conditions`](../branches-and-returns/blocks-in-conditions-lint.md) |  |
| `clippy::box_vec` | [`clippy::box_collection`](../boxes-and-memory-use/box-collection-lint.md) |  |
| `clippy::const_static_lifetime` | [`clippy::redundant_static_lifetimes`](../constants-and-statics/redundant-static-lifetimes-lint.md) |  |
| `clippy::cyclomatic_complexity` | [`clippy::cognitive_complexity`](../functions-and-closures/cognitive-complexity-lint.md) |  |
| `clippy::derive_hash_xor_eq` | [`clippy::derived_hash_with_manual_eq`](../traits-and-implementations/derived-hash-with-manual-eq-lint.md) |  |
| `clippy::disallowed_method` | [`clippy::disallowed_methods`](../banned-and-newer-apis/disallowed-methods-lint.md) |  |
| `clippy::disallowed_type` | [`clippy::disallowed_types`](../banned-and-newer-apis/disallowed-types-lint.md) |  |
| `clippy::empty_enum` | [`clippy::empty_enums`](../structs-and-enums/empty-enums-lint.md) | 1.92.0 |
| `clippy::eval_order_dependence` | [`clippy::mixed_read_write_in_expression`](../statements-and-bindings/mixed-read-write-in-expression-lint.md) |  |
| `clippy::filter_map` | [`clippy::manual_filter_map`](../iterator-chains/manual-filter-map-lint.md) | 1.53.0 |
| `clippy::find_map` | [`clippy::manual_find_map`](../iterator-chains/manual-find-map-lint.md) | 1.51.0 |
| `clippy::identity_conversion` | [`clippy::useless_conversion`](../casts-and-conversions/useless-conversion-lint.md) |  |
| `clippy::if_let_redundant_pattern_matching` | [`clippy::redundant_pattern_matching`](../match-and-patterns/redundant-pattern-matching-lint.md) | pre 1.29.0 |
| `clippy::if_let_some_result` | [`clippy::match_result_ok`](../option-and-result/match-result-ok-lint.md) |  |
| `clippy::incorrect_clone_impl_on_copy_type` | [`clippy::non_canonical_clone_impl`](../traits-and-implementations/non-canonical-clone-impl-lint.md) |  |
| `clippy::incorrect_partial_ord_impl_on_ord_type` | [`clippy::non_canonical_partial_ord_impl`](../traits-and-implementations/non-canonical-partial-ord-impl-lint.md) |  |
| `clippy::integer_arithmetic` | [`clippy::arithmetic_side_effects`](../arithmetic-and-bits/arithmetic-side-effects-lint.md) |  |
| `clippy::logic_bug` | [`clippy::overly_complex_bool_expr`](../comparisons-and-boolean-logic/overly-complex-bool-expr-lint.md) |  |
| `clippy::needless_if` | [`clippy::needless_ifs`](../branches-and-returns/needless-ifs-lint.md) | 1.92.0 |
| `clippy::new_without_default_derive` | [`clippy::new_without_default`](../traits-and-implementations/new-without-default-lint.md) |  |
| `clippy::option_and_then_some` | [`clippy::bind_instead_of_map`](../option-and-result/bind-instead-of-map-lint.md) |  |
| `clippy::option_expect_used`, `clippy::result_expect_used` | [`clippy::expect_used`](../panics-and-error-handling/expect-used-lint.md) |  |
| `clippy::option_map_unwrap_or`, `clippy::option_map_unwrap_or_else`, `clippy::result_map_unwrap_or_else` | [`clippy::map_unwrap_or`](../option-and-result/map-unwrap-or-lint.md) |  |
| `clippy::option_unwrap_used`, `clippy::result_unwrap_used` | [`clippy::unwrap_used`](../panics-and-error-handling/unwrap-used-lint.md) |  |
| `clippy::overflow_check_conditional` | [`clippy::panicking_overflow_checks`](../arithmetic-and-bits/panicking-overflow-checks-lint.md) |  |
| `clippy::ref_in_deref` | [`clippy::needless_borrow`](../references-and-borrowing/needless-borrow-lint.md) |  |
| `clippy::reverse_range_loop` | [`clippy::reversed_empty_ranges`](../collections-slices-and-ranges/reversed-empty-ranges-lint.md) |  |
| `clippy::single_char_push_str` | [`clippy::single_char_add_str`](../strings-and-characters/single-char-add-str-lint.md) |  |
| `clippy::stutter` | [`clippy::module_name_repetitions`](../naming/module-name-repetitions-lint.md) |  |
| `clippy::thread_local_initializer_can_be_made_const` | [`clippy::missing_const_for_thread_local`](../constants-and-statics/missing-const-for-thread-local-lint.md) |  |
| `clippy::to_string_in_display` | [`clippy::recursive_format_impl`](../formatting-and-printing/recursive-format-impl-lint.md) |  |
| `clippy::unchecked_duration_subtraction` | [`clippy::unchecked_time_subtraction`](../time-and-durations/unchecked-time-subtraction-lint.md) | 1.90.0 |
| `clippy::unwrap_or_else_default` | [`clippy::unwrap_or_default`](../option-and-result/unwrap-or-default-lint.md) |  |
| `clippy::zero_width_space` | [`clippy::invisible_characters`](../strings-and-characters/invisible-characters-lint.md) |  |

Source: [`deprecated_lints.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/deprecated_lints.rs#L53).
