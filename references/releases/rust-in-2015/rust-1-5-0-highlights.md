# Rust 1.5.0 (2015-12-10): Highlights

## Rust 1.5.0

* ~700 changes, numerous bugfixes

## Highlights

* Stabilized APIs:
  [`BinaryHeap::from`](../../core/convert/from-trait/from-trait-and-method.md#from), [`BinaryHeap::into_sorted_vec`](../../alloc/collections/binary-heap/binary-heap-struct/into-vec-and-into-sorted-vec.md#into_sorted_vec),
  [`BinaryHeap::into_vec`](../../alloc/collections/binary-heap/binary-heap-struct/into-vec-and-into-sorted-vec.md#into_vec), [`Condvar::wait_timeout`](../../std/sync/poison/condvar-struct/wait-timeout.md),
  [`FileTypeExt::is_block_device`](../../std/os/unix/fs/file-type-ext-trait/is-block-device-and-is-char-device.md#is_block_device), [`FileTypeExt::is_char_device`](../../std/os/unix/fs/file-type-ext-trait/is-block-device-and-is-char-device.md#is_char_device),
  [`FileTypeExt::is_fifo`](../../std/os/unix/fs/file-type-ext-trait/is-fifo.md), [`FileTypeExt::is_socket`](../../std/os/unix/fs/file-type-ext-trait/is-socket.md),
  [`FileTypeExt`](../../std/os/unix/fs/file-type-ext-trait/file-type-ext-trait.md), [`Formatter::alternate`](../../core/fmt/formatter-struct/alternate-and-sign-aware-zero-pad.md#alternate), [`Formatter::fill`](../../core/fmt/formatter-struct/fill-and-align.md#fill),
  [`Formatter::precision`](../../core/fmt/formatter-struct/width-and-precision.md#precision), [`Formatter::sign_aware_zero_pad`](../../core/fmt/formatter-struct/alternate-and-sign-aware-zero-pad.md#sign_aware_zero_pad),
  [`Formatter::sign_minus`](../../core/fmt/formatter-struct/sign-sign-plus-and-sign-minus.md#sign_minus), [`Formatter::sign_plus`](../../core/fmt/formatter-struct/sign-sign-plus-and-sign-minus.md#sign_plus),
  [`Formatter::width`](../../core/fmt/formatter-struct/width-and-precision.md#width), [`Iterator::cmp`](../../core/iter/iterator-trait/comparing/cmp-and-cmp-by.md#cmp), [`Iterator::eq`](../../core/iter/iterator-trait/comparing/eq-eq-by-and-ne.md#eq),
  [`Iterator::ge`](../../core/iter/iterator-trait/comparing/lt-le-gt-and-ge.md#ge), [`Iterator::gt`](../../core/iter/iterator-trait/comparing/lt-le-gt-and-ge.md#gt), [`Iterator::le`](../../core/iter/iterator-trait/comparing/lt-le-gt-and-ge.md#le),
  [`Iterator::lt`](../../core/iter/iterator-trait/comparing/lt-le-gt-and-ge.md#lt), [`Iterator::ne`](../../core/iter/iterator-trait/comparing/eq-eq-by-and-ne.md#ne), [`Iterator::partial_cmp`](../../core/iter/iterator-trait/comparing/partial-cmp-and-partial-cmp-by.md#partial_cmp),
  [`Path::canonicalize`](../../std/path/path-struct/canonicalize-absolute-and-normalize.md#canonicalize), [`Path::exists`](../../std/path/path-struct/filesystem-queries/exists-and-try-exists.md#exists), [`Path::is_dir`](../../std/path/path-struct/filesystem-queries/is-dir.md),
  [`Path::is_file`](../../std/path/path-struct/filesystem-queries/is-file.md), [`Path::metadata`](../../std/path/path-struct/filesystem-queries/metadata-and-symlink-metadata.md#metadata), [`Path::read_dir`](../../std/path/path-struct/filesystem-queries/read-dir.md),
  [`Path::read_link`](../../std/path/path-struct/filesystem-queries/read-link.md), [`Path::symlink_metadata`](../../std/path/path-struct/filesystem-queries/metadata-and-symlink-metadata.md#symlink_metadata),
  [`Utf8Error::valid_up_to`](../../core/str/utf8-error-valid-up-to-and-error-len.md#valid_up_to), [`Vec::resize`](../../alloc/vec/vec-struct/adding-elements/resize-and-resize-with.md#resize),
  [`VecDeque::as_mut_slices`](../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/as-slices-and-as-mut-slices.md#as_mut_slices), [`VecDeque::as_slices`](../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/as-slices-and-as-mut-slices.md#as_slices),
  [`VecDeque::insert`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/insert-and-insert-mut.md#insert), [`VecDeque::shrink_to_fit`](../../alloc/collections/vec-deque/vec-deque-struct/capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit),
  [`VecDeque::swap_remove_back`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/swap-remove-front-and-swap-remove-back.md#swap_remove_back), [`VecDeque::swap_remove_front`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/swap-remove-front-and-swap-remove-back.md#swap_remove_front),
  [`slice::split_first_mut`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_first_mut), [`slice::split_first`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_first),
  [`slice::split_last_mut`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_last_mut), [`slice::split_last`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_last),
  [`char::from_u32_unchecked`](../../core/primitive-types/char-type/integers-and-digits/from-u32-and-from-u32-unchecked.md#from_u32_unchecked), [`fs::canonicalize`](../../std/fs/canonicalize-function.md),
  [`str::MatchIndices`](../../core/str/match-indices-and-rmatch-indices-structs.md), [`str::RMatchIndices`](../../core/str/match-indices-and-rmatch-indices-structs.md),
  [`str::match_indices`](../../core/primitive-types/str-type/searching/match-indices-and-rmatch-indices.md#match_indices), [`str::rmatch_indices`](../../core/primitive-types/str-type/searching/match-indices-and-rmatch-indices.md#rmatch_indices),
  [`str::slice_mut_unchecked`](../../core/primitive-types/str-type/slicing/slice-unchecked-and-slice-mut-unchecked.md#slice_mut_unchecked), [`string::ParseError`](http://doc.rust-lang.org/nightly/std/string/enum.ParseError.html).
* Rust applications hosted on crates.io can be installed locally to
  `~/.cargo/bin` with the [`cargo install`](https://github.com/rust-lang/rfcs/blob/master/text/1200-cargo-install.md) command. Among other
  things this makes it easier to augment Cargo with new subcommands:
  when a binary named e.g. `cargo-foo` is found in `$PATH` it can be
  invoked as `cargo foo`.
* Crates with wildcard (`*`) dependencies will [emit warnings when
  published](https://github.com/rust-lang/rfcs/blob/master/text/1241-no-wildcard-deps.md). In 1.6 it will no longer be possible to publish
  crates with wildcard dependencies.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
