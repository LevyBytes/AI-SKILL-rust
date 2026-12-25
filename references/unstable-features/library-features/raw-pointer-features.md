# Unstable library features: raw pointers and `NonNull`

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `array_ptr_get` | `*const [T; N]::as_slice`, `*mut [T; N]::as_mut_slice`, `*const [T; N]::as_ptr` and 1 more | [#119834](https://github.com/rust-lang/rust/issues/119834) |
| `const_nonnull_with_exposed_provenance` | no public item | [#154215](https://github.com/rust-lang/rust/issues/154215) |
| `const_raw_ptr_comparison` | `*mut T::guaranteed_eq`, `*const T::guaranteed_eq`, `*mut T::guaranteed_ne` and 1 more | [#53020](https://github.com/rust-lang/rust/issues/53020) |
| `const_volatile` | no public item | [#159094](https://github.com/rust-lang/rust/issues/159094) |
| `pointer_is_aligned_to` | `*mut T::is_aligned_to`, `*const T::is_aligned_to`, `NonNull::is_aligned_to` | [#96284](https://github.com/rust-lang/rust/issues/96284) |
| `pointer_try_cast_aligned` | `NonNull::try_cast_aligned`, `*const T::try_cast_aligned`, `*mut T::try_cast_aligned` | [#141221](https://github.com/rust-lang/rust/issues/141221) |
| `ptr_as_uninit` | `*const [T]::as_uninit_slice`, `ptr::non_null::NonNull::as_uninit_ref`, `*mut [T]::as_uninit_slice` and 7 more | [#75402](https://github.com/rust-lang/rust/issues/75402) |
| `ptr_cast_array` | `*mut T::cast_array`, `*const T::cast_array`, `NonNull::cast_array` | [#144514](https://github.com/rust-lang/rust/issues/144514) |
| `ptr_cast_slice` | `NonNull::cast_slice`, `*mut T::cast_slice`, `pointer::cast_slice` | [#149103](https://github.com/rust-lang/rust/issues/149103) |
| `ptr_internals` | no public item | none |
| `ptr_mask` | `pointer::mask`, `*mut T::mask` | [#98290](https://github.com/rust-lang/rust/issues/98290) |
| `ptr_metadata` | `ptr::metadata::from_raw_parts_mut`, `DynMetadata::hash`, `DynMetadata::align_of` and 17 more | [#81513](https://github.com/rust-lang/rust/issues/81513) |
| `raw_slice_split` | `*mut [T]::split_at_mut`, `*mut [T]::split_at_mut_unchecked` | [#95595](https://github.com/rust-lang/rust/issues/95595) |
| `set_ptr_value` | `*mut T::with_metadata_of`, `*const T::with_metadata_of` | [#75091](https://github.com/rust-lang/rust/issues/75091) |
| `slice_ptr_get` | `*mut [T]::as_mut_ptr`, `NonNull::as_non_null_ptr`, `NonNull::get_unchecked_mut` and 4 more | [#74265](https://github.com/rust-lang/rust/issues/74265) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
