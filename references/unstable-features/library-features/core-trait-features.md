# Unstable library features: clone, conversion, coercion, operator and marker traits

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `bikeshed_guaranteed_no_drop` | no public item | none |
| `clone_to_uninit` | `clone::CloneToUninit`, `str::clone_to_uninit`, `IntersperseWith::clone_to_uninit` and 5 more | [#126799](https://github.com/rust-lang/rust/issues/126799) |
| `coerce_pointee_validated` | no public item | none |
| `coerce_unsized` | `ops::unsize::CoerceUnsized` | [#18598](https://github.com/rust-lang/rust/issues/18598) |
| `const_clone` | no public item | [#142757](https://github.com/rust-lang/rust/issues/142757) |
| `const_convert` | no public item | [#143773](https://github.com/rust-lang/rust/issues/143773) |
| `const_default` | no public item | [#143894](https://github.com/rust-lang/rust/issues/143894) |
| `const_ops` | no public item | [#143802](https://github.com/rust-lang/rust/issues/143802) |
| `const_param_ty_trait` | `marker::ConstParamTy_` | [#95174](https://github.com/rust-lang/rust/issues/95174) |
| `deref_pure_trait` | `ops::deref::DerefPure` | [#87121](https://github.com/rust-lang/rust/issues/87121) |
| `derive_clone_copy_internals` | no public item | none |
| `derive_coerce_pointee` | `marker::CoercePointee` | [#123430](https://github.com/rust-lang/rust/issues/123430) |
| `dispatch_from_dyn` | `ops::unsize::DispatchFromDyn` | none |
| `freeze` | `marker::Freeze` | [#121675](https://github.com/rust-lang/rust/issues/121675) |
| `legacy_receiver_trait` | no public item | none |
| `phantom_variance_markers` | `PhantomContravariantLifetime::new`, `PhantomCovariantLifetime::clone`, `PhantomCovariantLifetime::hash` and 53 more | [#135806](https://github.com/rust-lang/rust/issues/135806) |
| `share_trait` | `clone::Share`, `clone::Share::share` | [#156756](https://github.com/rust-lang/rust/issues/156756) |
| `trivial_clone` | `clone::TrivialClone` | none |
| `tuple_trait` | `marker::Tuple` | [#157987](https://github.com/rust-lang/rust/issues/157987) |
| `unsafe_unpin` | `marker::UnsafeUnpin` | [#125735](https://github.com/rust-lang/rust/issues/125735) |
| `unsize` | `marker::Unsize` | [#18598](https://github.com/rust-lang/rust/issues/18598) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
