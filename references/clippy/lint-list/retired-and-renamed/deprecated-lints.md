# Deprecated Clippy lints

These lints do nothing any more. Their names are kept so that attributes that use them still compile.

| Lint | Deprecation reason | Deprecated in |
| --- | --- | --- |
| `clippy::assign_ops` | Compound operators are harmless and linting on them is not in scope for clippy. | 1.30.0 |
| `clippy::extend_from_slice` | `Vec::extend_from_slice` is no longer faster than `Vec::extend` due to specialization. | pre 1.29.0 |
| `clippy::from_iter_instead_of_collect` | Lint has proved problematic. | 1.98.0 |
| `clippy::match_on_vec_items` | `clippy::indexing_slicing` covers indexing and slicing on `Vec<_>`. | 1.88.0 |
| `clippy::misaligned_transmute` | Split into `clippy::cast_ptr_alignment` and `clippy::transmute_ptr_to_ptr`. | pre 1.29.0 |
| `clippy::option_map_or_err_ok` | `clippy::manual_ok_or` covers this case. | 1.87.0 |
| `clippy::pub_enum_variant_names` | `clippy::enum_variant_names` now covers this case via the `avoid-breaking-exported-api` config. | 1.54.0 |
| `clippy::range_step_by_zero` | `Iterator::step_by(0)` now panics and is no longer an infinite iterator. | pre 1.29.0 |
| `clippy::regex_macro` | The `regex!` macro was removed from the regex crate in 2018. | 1.47.0 |
| `clippy::replace_consts` | `min_value` and `max_value` are now deprecated. | 1.44.0 |
| `clippy::should_assert_eq` | `assert!(a == b)` can now print the values the same way \`assert_eq!(a, b) can. | pre 1.29.0 |
| `clippy::string_to_string` | `clippy::implicit_clone` covers those cases. | 1.91.0 |
| `clippy::unsafe_vector_initialization` | The suggested alternative could be substantially slower. | pre 1.29.0 |
| `clippy::unstable_as_mut_slice` | `Vec::as_mut_slice` is now stable. | pre 1.29.0 |
| `clippy::unstable_as_slice` | `Vec::as_slice` is now stable. | pre 1.29.0 |
| `clippy::unused_collect` | `Iterator::collect` is now marked as `#[must_use]`. | 1.39.0 |
| `clippy::wrong_pub_self_convention` | `clippy::wrong_self_convention` now covers this case via the `avoid-breaking-exported-api` config. | 1.54.0 |

Source: [`deprecated_lints.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/deprecated_lints.rs#L15).
