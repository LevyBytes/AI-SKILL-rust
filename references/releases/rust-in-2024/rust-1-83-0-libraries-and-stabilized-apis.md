# Rust 1.83.0 (2024-11-28): Libraries and Stabilized APIs

## Libraries

- [Implement `PartialEq` for `ExitCode`.](https://github.com/rust-lang/rust/pull/127633)
- [Document that `catch_unwind` can deal with foreign exceptions without UB, although the exact behavior is unspecified.](https://github.com/rust-lang/rust/pull/128321)
- [Implement `Default` for `HashMap`/`HashSet` iterators that don't already have it.](https://github.com/rust-lang/rust/pull/128711)
- [Bump Unicode to version 16.0.0.](https://github.com/rust-lang/rust/pull/130183)
- [Change documentation of `ptr::add`/`sub` to not claim equivalence with `offset`.](https://github.com/rust-lang/rust/pull/130229)

## Stabilized APIs

- [`BufRead::skip_until`](../../alloc/io/buf-read-trait/skip-until.md)
- [`ControlFlow::break_value`](../../core/ops/early-return/control-flow-enum/converting-to-option-and-result.md#break_value)
- [`ControlFlow::continue_value`](../../core/ops/early-return/control-flow-enum/converting-to-option-and-result.md#continue_value)
- [`ControlFlow::map_break`](../../core/ops/early-return/control-flow-enum/map-break-and-map-continue.md#map_break)
- [`ControlFlow::map_continue`](../../core/ops/early-return/control-flow-enum/map-break-and-map-continue.md#map_continue)
- [`DebugList::finish_non_exhaustive`](../../core/fmt/debug-list-struct/finish-and-finish-non-exhaustive.md#finish_non_exhaustive)
- [`DebugMap::finish_non_exhaustive`](../../core/fmt/debug-map-struct/finish-and-finish-non-exhaustive.md#finish_non_exhaustive)
- [`DebugSet::finish_non_exhaustive`](../../core/fmt/debug-set-struct/finish-and-finish-non-exhaustive.md#finish_non_exhaustive)
- [`DebugTuple::finish_non_exhaustive`](../../core/fmt/debug-tuple-struct/finish-and-finish-non-exhaustive.md#finish_non_exhaustive)
- [`ErrorKind::ArgumentListTooLong`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::Deadlock`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::DirectoryNotEmpty`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::ExecutableFileBusy`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::FileTooLarge`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::HostUnreachable`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::IsADirectory`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::NetworkDown`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::NetworkUnreachable`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::NotADirectory`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::NotSeekable`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::ReadOnlyFilesystem`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::ResourceBusy`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::StaleNetworkFileHandle`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::StorageFull`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`ErrorKind::TooManyLinks`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`Option::get_or_insert_default`](../../core/option/option-enum/get-or-insert.md#get_or_insert_default)
- [`Waker::data`](../../core/task/waker-struct/data-and-vtable.md#data)
- [`Waker::new`](../../core/task/waker-struct/new-from-raw-and-from-fn-ptr.md#new)
- [`Waker::vtable`](../../core/task/waker-struct/data-and-vtable.md#vtable)
- [`char::MIN`](../../core/primitive-types/char-type/min-and-max.md#min)
- [`hash_map::Entry::insert_entry`](../../std/collections/hash-map/entry-enum/insert-entry.md)
- [`hash_map::VacantEntry::insert_entry`](../../std/collections/hash-map/vacant-entry-struct/insert-and-insert-entry.md#insert_entry)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
