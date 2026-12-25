# Unstable language features: types, traits, patterns and compiler internals

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `anonymous_lifetime_in_impl_trait` | Allows using anonymous lifetimes in argument-position impl-trait. | none |
| `associated_type_defaults` | Allows associated type defaults. | [#29661](https://github.com/rust-lang/rust/issues/29661) |
| `checked_type_aliases` | Allow to have type alias types for inter-crate use. | [#112792](https://github.com/rust-lang/rust/issues/112792) |
| `custom_mir` | Allows writing custom MIR | none |
| `dropck_eyepatch` | Allows using the `may_dangle` attribute (RFC 1327). | [#34761](https://github.com/rust-lang/rust/issues/34761) |
| `eii_internals` | Implementation details of externally implementable items | none |
| `exhaustive_patterns` | Allows exhaustive pattern matching on types that contain uninhabited types. | [#51085](https://github.com/rust-lang/rust/issues/51085) |
| `extern_types` | Allows defining `extern type`s. | [#43467](https://github.com/rust-lang/rust/issues/43467) |
| `field_projections` | Experimental field projections. | [#145383](https://github.com/rust-lang/rust/issues/145383) |
| `field_representing_type_raw` | Implementation details of field representing types. | none |
| `final_associated_functions` | Allows marking trait functions as `final` to prevent overriding impls | [#131179](https://github.com/rust-lang/rust/issues/131179) |
| `freeze_impls` | Allows impls for the Freeze trait. | [#121675](https://github.com/rust-lang/rust/issues/121675) |
| `generic_const_parameter_types` | Allows the type of const generics to depend on generic parameters | [#137626](https://github.com/rust-lang/rust/issues/137626) |
| `generic_pattern_types` | Allows any generic constants being used as pattern type range ends | [#136574](https://github.com/rust-lang/rust/issues/136574) |
| `guard_patterns` | Allows using guards in patterns. | [#129967](https://github.com/rust-lang/rust/issues/129967) |
| `impl_restriction` | Allows `impl(crate) trait Foo` restrictions. | [#105077](https://github.com/rust-lang/rust/issues/105077) |
| `impl_trait_in_assoc_type` | Allows `impl Trait` to be used inside associated types (RFC 2515). | [#63063](https://github.com/rust-lang/rust/issues/63063) |
| `impl_trait_in_bindings` | Allows `impl Trait` in bindings (`let`). | [#63065](https://github.com/rust-lang/rust/issues/63065) |
| `impl_trait_in_fn_trait_return` | Allows `impl Trait` as output type in `Fn` traits in return position of functions. | [#99697](https://github.com/rust-lang/rust/issues/99697) |
| `inherent_associated_types` | Allows associated types in inherent impls. | [#8995](https://github.com/rust-lang/rust/issues/8995) |
| `min_adt_const_params` | Allows additional const parameter types, such as [u8; 10] or user defined types. User defined types must not have fields more private than the type itself. | [#154042](https://github.com/rust-lang/rust/issues/154042) |
| `min_specialization` | A minimal, sound subset of specialization intended to be used by the standard library until the soundness issues with specialization are fixed. | [#31844](https://github.com/rust-lang/rust/issues/31844) |
| `more_maybe_bounds` | Allows using `?Trait` trait bounds in more contexts. | none |
| `mut_ref` | Allows `mut ref` and `mut ref mut` identifier patterns. | [#123076](https://github.com/rust-lang/rust/issues/123076) |
| `mut_restriction` | Allows `mut(crate) field: Type` restrictions. | [#105077](https://github.com/rust-lang/rust/issues/105077) |
| `named_fn_trait_parameters` | Allows providing names to parameters of `impl Fn` etc | [#158499](https://github.com/rust-lang/rust/issues/158499) |
| `negative_bounds` | Allow negative trait bounds. This is an internal-only feature for testing the trait solver! | none |
| `never_patterns` | Allows the `!` pattern. | [#118155](https://github.com/rust-lang/rust/issues/118155) |
| `non_lifetime_binders` | Allows `for<T>` binders in where-clauses | [#108185](https://github.com/rust-lang/rust/issues/108185) |
| `pattern_complexity_limit` | Set the maximum pattern complexity allowed (not limited by default). | none |
| `pattern_types` | Allows using pattern types. | [#123646](https://github.com/rust-lang/rust/issues/123646) |
| `profiler_runtime` | Not described upstream | [#42524](https://github.com/rust-lang/rust/issues/42524) |
| `reborrow` | Allows the `Reborrow` and `CoerceShared` traits. | [#145612](https://github.com/rust-lang/rust/issues/145612) |
| `return_type_notation` | Allows bounding the return type of AFIT/RPITIT. | [#109417](https://github.com/rust-lang/rust/issues/109417) |
| `sized_hierarchy` | Introduces a hierarchy of `Sized` traits (RFC 3729). | [#144404](https://github.com/rust-lang/rust/issues/144404) |
| `specialization` | Allows specialization of implementations (RFC 1210). | [#31844](https://github.com/rust-lang/rust/issues/31844) |
| `structural_match` | Allows using `#[structural_match]` which indicates that a type is structurally matchable. FIXME: Subsumed by trait `StructuralPartialEq`, cannot move to removed until a library feature with the same name exists. | [#31434](https://github.com/rust-lang/rust/issues/31434) |
| `supertrait_item_shadowing` | Allows subtrait items to shadow supertrait items. | [#89151](https://github.com/rust-lang/rust/issues/89151) |
| `test_binder_constraints` | Perma-unstable, only used in the test suite for binders (`for<'a>`). | none |
| `test_incomplete_feature` | Perma-unstable, only used to test the `incomplete_features` lint. | none |
| `transmute_generic_consts` | Allows for transmuting between arrays with sizes that contain generic consts. | [#109929](https://github.com/rust-lang/rust/issues/109929) |
| `trivial_bounds` | Allows inconsistent bounds in where clauses. | [#48214](https://github.com/rust-lang/rust/issues/48214) |
| `unnamed_enum_variants` | Allows using `_ = <range-or-int>` enum variants. | [#156628](https://github.com/rust-lang/rust/issues/156628) |
| `unsafe_binders` | Allows using `unsafe<'a> &'a T` unsafe binder types. | [#130516](https://github.com/rust-lang/rust/issues/130516) |
| `unsafe_fields` | Allows declaring fields `unsafe`. | [#132922](https://github.com/rust-lang/rust/issues/132922) |
| `unsized_const_params` | Allows const generic parameters to be defined with types that are not `Sized`, e.g. `fn foo<const N: [u8]>() {`. | [#95174](https://github.com/rust-lang/rust/issues/95174) |
| `view_types` | Allows view types. | [#155938](https://github.com/rust-lang/rust/issues/155938) |
| `with_negative_coherence` | Use for stable + negative coherence and strict coherence depending on trait's rustc\_strict\_coherence value. | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
