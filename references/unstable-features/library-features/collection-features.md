# Unstable library features: `Vec`, maps, sets and other collections

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `binary_heap_as_mut_slice` | `BinaryHeap::as_mut_slice` | [#154009](https://github.com/rust-lang/rust/issues/154009) |
| `binary_heap_drain_sorted` | `DrainSorted::fmt`, `collections::binary_heap::DrainSorted`, `DrainSorted::size_hint` and 4 more | [#59278](https://github.com/rust-lang/rust/issues/59278) |
| `binary_heap_from_raw_vec` | `BinaryHeap::from_raw_vec` | [#152500](https://github.com/rust-lang/rust/issues/152500) |
| `binary_heap_into_iter_sorted` | `IntoIterSorted::Item`, `collections::binary_heap::IntoIterSorted`, `IntoIterSorted::clone` and 4 more | [#59278](https://github.com/rust-lang/rust/issues/59278) |
| `binary_heap_peek_mut_refresh` | `PeekMut::refresh` | [#138355](https://github.com/rust-lang/rust/issues/138355) |
| `binary_heap_pop_if` | `BinaryHeap::pop_if` | [#151828](https://github.com/rust-lang/rust/issues/151828) |
| `btree_cursors` | `CursorMut::fmt`, `CursorMut::peek_prev`, `Cursor::peek_next` and 49 more | [#107540](https://github.com/rust-lang/rust/issues/107540) |
| `btree_merge` | `BTreeMap::merge` | [#152152](https://github.com/rust-lang/rust/issues/152152) |
| `btree_set_entry` | `collections::btree::set::BTreeSet::entry`, `Entry::insert`, `OccupiedEntry::fmt` and 14 more | [#133549](https://github.com/rust-lang/rust/issues/133549) |
| `btreemap_alloc` | `BTreeMap::new_in`, `BTreeSet::new_in` | [#163177](https://github.com/rust-lang/rust/issues/163177) |
| `const_btree_len` | no public item | [#71835](https://github.com/rust-lang/rust/issues/71835) |
| `container_error_extra` | no public item | none |
| `deque_extend_front` | `Splice::size_hint`, `VecDeque::extend_front`, `VecDeque::prepend_from_within` and 9 more | [#146975](https://github.com/rust-lang/rust/issues/146975) |
| `drain_keep_rest` | `Drain::keep_rest` | [#101122](https://github.com/rust-lang/rust/issues/101122) |
| `hash_map_internals` | no public item | none |
| `hash_map_macro` | `hash_map` | [#144032](https://github.com/rust-lang/rust/issues/144032) |
| `hash_set_entry` | `HashSet::entry`, `OccupiedEntry::remove`, `Entry::get` and 14 more | [#60896](https://github.com/rust-lang/rust/issues/60896) |
| `linked_list_cursors` | `Cursor::peek_prev`, `Cursor::clone`, `CursorMut::splice_before` and 39 more | [#58533](https://github.com/rust-lang/rust/issues/58533) |
| `linked_list_remove` | `LinkedList::remove` | [#69210](https://github.com/rust-lang/rust/issues/69210) |
| `linked_list_retain` | `LinkedList::retain` | [#114135](https://github.com/rust-lang/rust/issues/114135) |
| `map_try_insert` | `collections::btree::map::entry::OccupiedError`, `OccupiedError::fmt`, `collections::btree::map::BTreeMap::try_insert` and 2 more | [#82766](https://github.com/rust-lang/rust/issues/82766) |
| `try_entry` | `Entry::or_try_insert_with`, `Entry::or_try_insert_with_key` | [#157354](https://github.com/rust-lang/rust/issues/157354) |
| `try_reserve_kind` | `TryReserveErrorKind::eq`, `TryReserveErrorKind::fmt`, `collections::TryReserveErrorKind` and 4 more | [#48043](https://github.com/rust-lang/rust/issues/48043) |
| `try_with_capacity` | `Vec::try_with_capacity`, `VecDeque::try_with_capacity`, `String::try_with_capacity` | [#91913](https://github.com/rust-lang/rust/issues/91913) |
| `vec_as_non_null` | `vec::Vec::as_non_null` | [#157843](https://github.com/rust-lang/rust/issues/157843) |
| `vec_deque_extract_if` | `collections::vec_deque::extract_if::ExtractIf`, `ExtractIf::next`, `ExtractIf::drop` and 4 more | [#147750](https://github.com/rust-lang/rust/issues/147750) |
| `vec_deque_iter_as_slices` | `IterMut::as_slices`, `IterMut::into_slices`, `Iter::as_slices` and 1 more | [#123947](https://github.com/rust-lang/rust/issues/123947) |
| `vec_deque_retain_range` | `VecDeque::truncate_to_range` | [#156215](https://github.com/rust-lang/rust/issues/156215) |
| `vec_fallible_shrink` | `Vec::try_shrink_to`, `Vec::try_shrink_to_fit` | [#152350](https://github.com/rust-lang/rust/issues/152350) |
| `vec_into_chunks` | `Vec::into_chunks` | [#142137](https://github.com/rust-lang/rust/issues/142137) |
| `vec_peek_mut` | `vec::Vec::peek_mut`, `PeekMut::fmt`, `PeekMut::deref` and 4 more | [#122742](https://github.com/rust-lang/rust/issues/122742) |
| `vec_push_within_capacity` | `Vec::push_within_capacity` | [#100486](https://github.com/rust-lang/rust/issues/100486) |
| `vec_recycle` | `Vec::recycle` | [#148227](https://github.com/rust-lang/rust/issues/148227) |
| `vec_split_at_spare` | `Vec::split_at_spare_mut` | [#81944](https://github.com/rust-lang/rust/issues/81944) |
| `vec_try_remove` | `Vec::try_remove` | [#146954](https://github.com/rust-lang/rust/issues/146954) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
