# Clippy lints that moved into `rustc`

The compiler has these lints now, so the current name has no `clippy::` prefix. An empty last column means that Clippy's source records no version.

| Old name | Lint in `rustc` | Renamed in |
| --- | --- | --- |
| `clippy::cast_ref_to_mut` | `invalid_reference_casting` |  |
| `clippy::clone_double_ref` | `suspicious_double_ref_op` |  |
| `clippy::cmp_nan` | `invalid_nan_comparisons` |  |
| `clippy::double_neg` | `double_negations` | 1.86.0 |
| `clippy::drop_bounds` | `drop_bounds` |  |
| `clippy::drop_copy` | `dropping_copy_types` |  |
| `clippy::drop_ref` | `dropping_references` |  |
| `clippy::fn_address_comparisons` | `unpredictable_function_pointer_comparisons` |  |
| `clippy::fn_null_check` | `useless_ptr_null_checks` |  |
| `clippy::for_loop_over_option` | `for_loops_over_fallibles` |  |
| `clippy::for_loop_over_result` | `for_loops_over_fallibles` |  |
| `clippy::for_loops_over_fallibles` | `for_loops_over_fallibles` |  |
| `clippy::forget_copy` | `forgetting_copy_types` |  |
| `clippy::forget_ref` | `forgetting_references` |  |
| `clippy::into_iter_on_array` | `array_into_iter` |  |
| `clippy::invalid_atomic_ordering` | `invalid_atomic_ordering` |  |
| `clippy::invalid_null_ptr_usage` | `invalid_null_arguments` | 1.88.0 |
| `clippy::invalid_ref` | `invalid_value` |  |
| `clippy::invalid_utf8_in_unchecked` | `invalid_from_utf8_unchecked` |  |
| `clippy::let_underscore_drop` | `let_underscore_drop` |  |
| `clippy::maybe_misused_cfg` | `unexpected_cfgs` | 1.80.0 |
| `clippy::mem_discriminant_non_enum` | `enum_intrinsics_non_enums` |  |
| `clippy::mismatched_target_os` | `unexpected_cfgs` | 1.80.0 |
| `clippy::panic_params` | `non_fmt_panics` |  |
| `clippy::positional_named_format_parameters` | `named_arguments_used_positionally` |  |
| `clippy::temporary_cstring_as_ptr` | `dangling_pointers_from_temporaries` |  |
| `clippy::transmute_float_to_int` | `unnecessary_transmutes` | 1.88.0 |
| `clippy::transmute_int_to_char` | `unnecessary_transmutes` | 1.88.0 |
| `clippy::transmute_int_to_float` | `unnecessary_transmutes` | 1.88.0 |
| `clippy::transmute_num_to_bytes` | `unnecessary_transmutes` | 1.88.0 |
| `clippy::undropped_manually_drops` | `undropped_manually_drops` |  |
| `clippy::unknown_clippy_lints` | `unknown_lints` |  |
| `clippy::unused_label` | `unused_labels` |  |
| `clippy::vtable_address_comparisons` | `ambiguous_wide_pointer_comparisons` |  |

Source: [`deprecated_lints.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/deprecated_lints.rs#L53).
