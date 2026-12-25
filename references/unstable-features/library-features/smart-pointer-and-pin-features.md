# Unstable library features: `Box`, `Rc`, `Arc`, `Cow` and `Pin`

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `alloc_slice_into_array` | `Box::into_array`, `Vec::into_array`, `Rc::into_array` and 1 more | [#148082](https://github.com/rust-lang/rust/issues/148082) |
| `arc_is_unique` | `Arc::is_unique` | [#138938](https://github.com/rust-lang/rust/issues/138938) |
| `arc_raw_get_strong` | `Rc::strong_count_from_raw`, `Arc::strong_count_from_raw` | [#157021](https://github.com/rust-lang/rust/issues/157021) |
| `box_as_non_null` | `boxed::Box::as_non_null` | [#157345](https://github.com/rust-lang/rust/issues/157345) |
| `box_into_boxed_slice` | `Box::into_boxed_slice` | [#71582](https://github.com/rust-lang/rust/issues/71582) |
| `box_into_inner` | `Box::into_inner` | [#80437](https://github.com/rust-lang/rust/issues/80437) |
| `clone_from_ref` | `Box::clone_from_ref_in`, `Rc::try_clone_from_ref`, `Arc::try_clone_from_ref` and 9 more | [#149075](https://github.com/rust-lang/rust/issues/149075) |
| `cow_is_borrowed` | `Cow::is_owned`, `Cow::is_borrowed` | [#65143](https://github.com/rust-lang/rust/issues/65143) |
| `downcast_unchecked` | `Box::downcast_unchecked`, `Rc::downcast_unchecked`, `Arc::downcast_unchecked` | [#90850](https://github.com/rust-lang/rust/issues/90850) |
| `get_mut_unchecked` | `Rc::get_mut_unchecked`, `sync::Arc::get_mut_unchecked` | [#63292](https://github.com/rust-lang/rust/issues/63292) |
| `pin_coerce_unsized_trait` | `pin::PinSafePointer` | [#150112](https://github.com/rust-lang/rust/issues/150112) |
| `pin_derefmut_internals` | no public item | none |
| `pin_macro_internals` | no public item | none |
| `smart_pointer_try_map` | `Box::try_map`, `UniqueRc::try_map`, `UniqueArc::try_map` and 2 more | [#144419](https://github.com/rust-lang/rust/issues/144419) |
| `thin_box` | `ThinBox::drop`, `ThinBox::source`, `ThinBox::fmt` and 8 more | [#92791](https://github.com/rust-lang/rust/issues/92791) |
| `unique_rc_arc` | `UniqueRc::Target`, `sync::UniqueArc::new_in`, `UniqueRc::from` and 62 more | [#112566](https://github.com/rust-lang/rust/issues/112566) |
| `unsafe_pinned` | `UnsafePinned::new`, `pin::unsafe_pinned::UnsafePinned::get`, `pin::unsafe_pinned::UnsafePinned` and 8 more | [#125735](https://github.com/rust-lang/rust/issues/125735) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
