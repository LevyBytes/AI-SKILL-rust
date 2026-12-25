# Unstable library features: slices and arrays

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `array_into_iter_constructors` | `IntoIter::empty`, `IntoIter::new_unchecked` | [#91583](https://github.com/rust-lang/rust/issues/91583) |
| `array_try_from_fn` | `array::try_from_fn` | [#89379](https://github.com/rust-lang/rust/issues/89379) |
| `array_try_map` | `[T; N]::try_map` | [#79711](https://github.com/rust-lang/rust/issues/79711) |
| `const_array` | no public item | [#147606](https://github.com/rust-lang/rust/issues/147606) |
| `const_binary_search` | no public item | [#159532](https://github.com/rust-lang/rust/issues/159532) |
| `const_index` | no public item | [#143775](https://github.com/rust-lang/rust/issues/143775) |
| `const_slice_from_mut_ptr_range` | no public item | [#89792](https://github.com/rust-lang/rust/issues/89792) |
| `const_slice_from_ptr_range` | no public item | [#89792](https://github.com/rust-lang/rust/issues/89792) |
| `const_slice_make_iter` | no public item | [#137737](https://github.com/rust-lang/rust/issues/137737) |
| `const_split_off_first_last` | no public item | [#138539](https://github.com/rust-lang/rust/issues/138539) |
| `const_swap_with_slice` | no public item | [#142204](https://github.com/rust-lang/rust/issues/142204) |
| `get_disjoint_mut_helpers` | `slice::GetDisjointMutIndex`, `usize::is_in_bounds`, `Range::is_in_bounds` and 6 more | none |
| `slice_concat_ext` | `[V]::join`, `[S]::join`, `[V]::concat` and 3 more | [#27747](https://github.com/rust-lang/rust/issues/27747) |
| `slice_concat_trait` | `Concat::concat`, `Join::Output`, `slice::Join` and 3 more | [#27747](https://github.com/rust-lang/rust/issues/27747) |
| `slice_from_ptr_range` | `slice::raw::from_mut_ptr_range`, `slice::raw::from_ptr_range` | [#89792](https://github.com/rust-lang/rust/issues/89792) |
| `slice_index_methods` | `SliceIndex::index`, `SliceIndex::get_unchecked`, `SliceIndex::get` and 3 more | none |
| `slice_internals` | no public item | none |
| `slice_iter_mut_as_mut_slice` | `IterMut::as_mut_slice` | [#93079](https://github.com/rust-lang/rust/issues/93079) |
| `slice_partial_sort_unstable` | `[T]::partial_sort_unstable_by`, `[T]::partial_sort_unstable_by_key`, `[T]::partial_sort_unstable` | [#149046](https://github.com/rust-lang/rust/issues/149046) |
| `slice_partition_dedup` | `[T]::partition_dedup`, `[T]::partition_dedup_by`, `[T]::partition_dedup_by_key` | [#54279](https://github.com/rust-lang/rust/issues/54279) |
| `slice_pattern` | `SlicePattern::as_slice`, `slice::SlicePattern`, `SlicePattern::Item` | [#56345](https://github.com/rust-lang/rust/issues/56345) |
| `slice_range` | `slice::index::try_range`, `slice::index::range` | [#76393](https://github.com/rust-lang/rust/issues/76393) |
| `slice_shift` | `slice::shift_right`, `slice::shift_left` | [#151772](https://github.com/rust-lang/rust/issues/151772) |
| `slice_split_once` | `[T]::rsplit_once`, `[T]::split_once` | [#112811](https://github.com/rust-lang/rust/issues/112811) |
| `slice_swap_unchecked` | `[T]::swap_unchecked` | [#88539](https://github.com/rust-lang/rust/issues/88539) |
| `sliceindex_wrappers` | `Clamp::fmt`, `Clamp::index`, `Clamp::get_mut` and 16 more | [#146179](https://github.com/rust-lang/rust/issues/146179) |
| `sort_floats` | `[f32]::sort_floats`, `[f64]::sort_floats` | [#93396](https://github.com/rust-lang/rust/issues/93396) |
| `split_array` | `[T; N]::rsplit_array_ref`, `[T; N]::split_array_ref`, `[T; N]::rsplit_array_mut` and 1 more | [#90091](https://github.com/rust-lang/rust/issues/90091) |
| `split_as_slice` | `Split::as_slice` | [#96137](https://github.com/rust-lang/rust/issues/96137) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
