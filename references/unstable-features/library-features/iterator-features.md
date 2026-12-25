# Unstable library features: iterators

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_iter` | no public item | [#92476](https://github.com/rust-lang/rust/issues/92476) |
| `copied_into_inner` | no public item | none |
| `exact_size_is_empty` | `ExactSizeIterator::is_empty` | [#35428](https://github.com/rust-lang/rust/issues/35428) |
| `extend_one` | `Extend::extend_one`, `Extend::extend_reserve` | [#72631](https://github.com/rust-lang/rust/issues/72631) |
| `extend_one_unchecked` | no public item | none |
| `inplace_iteration` | no public item | none |
| `iter_advance_by` | `iter::traits::iterator::Iterator::advance_by`, `DoubleEndedIterator::advance_back_by` | [#77404](https://github.com/rust-lang/rust/issues/77404) |
| `iter_array_chunks` | `ArrayChunks::len`, `ArrayChunks::fold`, `ArrayChunks::fmt` and 13 more | [#100450](https://github.com/rust-lang/rust/issues/100450) |
| `iter_collect_into` | `Iterator::collect_into` | [#94780](https://github.com/rust-lang/rust/issues/94780) |
| `iter_from_coroutine` | `FromCoroutine::Item`, `FromCoroutine::fmt`, `iter::sources::from_coroutine::FromCoroutine` and 3 more | [#43122](https://github.com/rust-lang/rust/issues/43122) |
| `iter_intersperse` | `IntersperseWith::fold`, `iter::adapters::intersperse::IntersperseWith`, `Intersperse::Item` and 13 more | [#79524](https://github.com/rust-lang/rust/issues/79524) |
| `iter_is_partitioned` | `iter::traits::iterator::Iterator::is_partitioned` | [#62544](https://github.com/rust-lang/rust/issues/62544) |
| `iter_macro` | `iter::sources::generator::iter` | [#142269](https://github.com/rust-lang/rust/issues/142269) |
| `iter_map_windows` | `iter::traits::iterator::Iterator::map_windows`, `MapWindows::Item`, `MapWindows::next` and 4 more | [#87155](https://github.com/rust-lang/rust/issues/87155) |
| `iter_next_chunk` | `DoubleEndedIterator::next_chunk_back`, `Iterator::next_chunk` | [#98326](https://github.com/rust-lang/rust/issues/98326) |
| `iter_order_by` | `Iterator::eq_by`, `Iterator::partial_cmp_by`, `Iterator::cmp_by` | [#64295](https://github.com/rust-lang/rust/issues/64295) |
| `iter_partition_in_place` | `iter::traits::iterator::Iterator::partition_in_place` | [#62543](https://github.com/rust-lang/rust/issues/62543) |
| `iterator_try_collect` | `Iterator::try_collect` | [#94047](https://github.com/rust-lang/rust/issues/94047) |
| `iterator_try_reduce` | `Iterator::try_reduce` | [#87053](https://github.com/rust-lang/rust/issues/87053) |
| `next_index` | `Enumerate::next_index` | [#130711](https://github.com/rust-lang/rust/issues/130711) |
| `rev_into_inner` | `Rev::into_inner` | [#144277](https://github.com/rust-lang/rust/issues/144277) |
| `std_internals` | `ByRefSized::Item`, `ByRefSized::try_rfold`, `ByRefSized::fold` and 13 more | none |
| `step_trait` | `u8::steps_between`, `usize::backward_unchecked`, `NonZero::forward_checked` and 152 more | [#42168](https://github.com/rust-lang/rust/issues/42168) |
| `trusted_fused` | no public item | none |
| `trusted_len` | `iter::traits::marker::TrustedLen` | [#37572](https://github.com/rust-lang/rust/issues/37572) |
| `trusted_random_access` | no public item | none |
| `trusted_step` | `iter::traits::marker::TrustedStep` | [#85731](https://github.com/rust-lang/rust/issues/85731) |
| `try_find` | `Iterator::try_find` | [#63178](https://github.com/rust-lang/rust/issues/63178) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
