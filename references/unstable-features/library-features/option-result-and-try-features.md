# Unstable library features: `Option`, `Result`, `bool` and the `Try` trait

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_bool` | no public item | [#151531](https://github.com/rust-lang/rust/issues/151531) |
| `const_control_flow` | no public item | [#148739](https://github.com/rust-lang/rust/issues/148739) |
| `const_never_short_circuit` | no public item | none |
| `const_option_ops` | no public item | [#143956](https://github.com/rust-lang/rust/issues/143956) |
| `const_result_trait_fn` | no public item | [#144211](https://github.com/rust-lang/rust/issues/144211) |
| `const_result_unwrap_unchecked` | no public item | [#148714](https://github.com/rust-lang/rust/issues/148714) |
| `const_try_residual` | no public item | [#91285](https://github.com/rust-lang/rust/issues/91285) |
| `control_flow_into_value` | `ControlFlow::into_value` | [#137461](https://github.com/rust-lang/rust/issues/137461) |
| `option_array_transpose` | `[Option::transpose` | [#130828](https://github.com/rust-lang/rust/issues/130828) |
| `option_get_or_try_insert_with` | `Option::get_or_try_insert_with` | [#143648](https://github.com/rust-lang/rust/issues/143648) |
| `option_into_flat_iter` | `OptionFlatten::next_back`, `OptionFlatten::nth`, `OptionFlatten::size_hint` and 15 more | [#148441](https://github.com/rust-lang/rust/issues/148441) |
| `option_reduce` | `Option::reduce` | [#144273](https://github.com/rust-lang/rust/issues/144273) |
| `option_reference_flattening` | `Option::flatten_ref`, `Option::flatten_mut` | [#149221](https://github.com/rust-lang/rust/issues/149221) |
| `option_zip` | `option::Option::zip_with` | [#70086](https://github.com/rust-lang/rust/issues/70086) |
| `pub_crate_should_not_need_unstable_attr` | no public item | none |
| `try_trait_v2` | `Poll::Residual`, `Poll::from_residual`, `ControlFlow::from_output` and 24 more | [#84277](https://github.com/rust-lang/rust/issues/84277) |
| `try_trait_v2_residual` | `Option::TryType`, `ops::try_trait::Residual`, `ControlFlow::TryType` and 2 more | [#91285](https://github.com/rust-lang/rust/issues/91285) |
| `try_trait_v2_yeet` | `Result::from_residual`, `Option::from_residual`, `ops::try_trait::Yeet` and 1 more | [#96374](https://github.com/rust-lang/rust/issues/96374) |
| `unwrap_infallible` | `Result::into_ok`, `Result::into_err` | [#61695](https://github.com/rust-lang/rust/issues/61695) |
| `yeet_desugar_details` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
