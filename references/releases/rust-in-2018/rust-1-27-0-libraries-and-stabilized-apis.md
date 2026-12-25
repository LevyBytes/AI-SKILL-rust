# Rust 1.27.0 (2018-06-21): Libraries and Stabilized APIs

## Libraries

- [SIMD (Single Instruction Multiple Data) on x86/x86_64 is now stable.](https://github.com/rust-lang/rust/pull/49664/)
  This includes [`arch::x86`](../../core/arch/x86/x86-module.md) & [`arch::x86_64`](../../core/arch/x86-64/x86-64-module.md) modules which contain
  SIMD intrinsics, a new macro called `is_x86_feature_detected!`, the
  `#[target_feature(enable="")]` attribute, and adding `target_feature = ""` to
  the `cfg` attribute.
- [A lot of methods for `[u8]`, `f32`, and `f64` previously only available in
  std are now available in core.](https://github.com/rust-lang/rust/pull/49896/)
- [The generic `Rhs` type parameter on `ops::{Shl, ShlAssign, Shr}` now defaults
  to `Self`.](https://github.com/rust-lang/rust/pull/49630/)
- [`std::str::replace` now has the `#[must_use]` attribute](https://github.com/rust-lang/rust/pull/50177/) to clarify
  that the operation isn't done in place.
- [`Clone::clone`, `Iterator::collect`, and `ToOwned::to_owned` now have
  the `#[must_use]` attribute](https://github.com/rust-lang/rust/pull/49533/) to warn about unused potentially
  expensive allocations.

## Stabilized APIs

- [`DoubleEndedIterator::rfind`](../../core/iter/double-ended-iterator-trait/rfind.md)
- [`DoubleEndedIterator::rfold`](../../core/iter/double-ended-iterator-trait/rfold.md)
- [`DoubleEndedIterator::try_rfold`](../../core/iter/double-ended-iterator-trait/try-rfold.md)
- [`Duration::from_micros`](../../core/duration-struct/from-secs-from-millis-and-from-micros.md#from_micros)
- [`Duration::from_nanos`](../../core/duration-struct/from-nanos-and-from-nanos-u128.md#from_nanos)
- [`Duration::subsec_micros`](../../core/duration-struct/subsec-millis-micros-and-nanos.md#subsec_micros)
- [`Duration::subsec_millis`](../../core/duration-struct/subsec-millis-micros-and-nanos.md#subsec_millis)
- [`HashMap::remove_entry`](../../std/collections/hash-map/hash-map-struct/remove-and-remove-entry.md#remove_entry)
- [`Iterator::try_fold`](../../core/iter/iterator-trait/folding/try-fold.md)
- [`Iterator::try_for_each`](../../core/iter/iterator-trait/folding/try-for-each.md)
- [`NonNull::cast`](../../core/ptr/non-null-struct/casting-to-another-type.md#cast)
- [`Option::filter`](../../core/option/option-enum/filter.md)
- [`String::replace_range`](../../alloc/string/string-struct/replace-range.md)
- [`Take::set_limit`](../../core/io/take-struct/limit-set-limit-and-position.md#set_limit)
- [`hint::unreachable_unchecked`](../../core/hint/unreachable-unchecked-function.md)
- [`os::unix::process::parent_id`](../../std/os/unix/process/parent-id.md)
- [`ptr::swap_nonoverlapping`](../../core/ptr/swap-nonoverlapping-function.md)
- [`slice::rsplit_mut`](../../core/primitive-types/slice-type/splitting/rsplit-and-rsplit-mut.md#rsplit_mut)
- [`slice::rsplit`](../../core/primitive-types/slice-type/splitting/rsplit-and-rsplit-mut.md#rsplit)
- [`slice::swap_with_slice`](../../core/primitive-types/slice-type/filling-and-copying/swap-with-slice.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
