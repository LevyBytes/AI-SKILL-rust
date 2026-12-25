# Rust 1.59.0 (2022-02-24): Libraries and Stabilized APIs

## Libraries

- [Remove unnecessary bounds for some Hash{Map,Set} methods](https://github.com/rust-lang/rust/pull/91593/)

## Stabilized APIs

- [`std::thread::available_parallelism`](../../std/thread/available-parallelism-function.md)
- [`Result::copied`](../../core/result/result-enum/copied.md#copied)
- [`Result::cloned`](../../core/result/result-enum/cloned.md#cloned)
- [`arch::asm!`](../../core/arch/asm-naked-asm-and-global-asm.md)
- [`arch::global_asm!`](../../core/arch/asm-naked-asm-and-global-asm.md)
- [`ops::ControlFlow::is_break`](../../core/ops/early-return/control-flow-enum/is-break-and-is-continue.md#is_break)
- [`ops::ControlFlow::is_continue`](../../core/ops/early-return/control-flow-enum/is-break-and-is-continue.md#is_continue)
- [`TryFrom<char> for u8`](../../core/primitive-types/char-type/char-type.md)
- [`char::TryFromCharError`](../../core/char/char-try-from-error-and-try-from-char-error.md)
  implementing `Clone`, `Debug`, `Display`, `PartialEq`, `Copy`, `Eq`, `Error`
- [`iter::zip`](../../core/iter/adapter-types/zip-function-and-zip-struct.md)
- [`NonZeroU8::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU8.html#method.is_power_of_two)
- [`NonZeroU16::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU16.html#method.is_power_of_two)
- [`NonZeroU32::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU32.html#method.is_power_of_two)
- [`NonZeroU64::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU64.html#method.is_power_of_two)
- [`NonZeroU128::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroU128.html#method.is_power_of_two)
- [`NonZeroUsize::is_power_of_two`](https://doc.rust-lang.org/stable/core/num/struct.NonZeroUsize.html#method.is_power_of_two)
- [`DoubleEndedIterator for ToLowercase`](../../core/char/to-uppercase-to-titlecase-and-to-lowercase-structs.md)
- [`DoubleEndedIterator for ToUppercase`](../../core/char/to-uppercase-to-titlecase-and-to-lowercase-structs.md)
- [`TryFrom<&mut [T]> for [T; N]`](../../core/convert/try-from-trait.md)
- [`UnwindSafe for Once`](../../std/sync/once-struct/once-struct.md)
- [`RefUnwindSafe for Once`](../../std/sync/once-struct/once-struct.md)
- [armv8 neon intrinsics for aarch64](https://github.com/rust-lang/stdarch/pull/1266)

Const-stable:

- [`mem::MaybeUninit::as_ptr`](../../core/mem/maybe-uninit-union/as-ptr-and-as-mut-ptr.md#as_ptr)
- [`mem::MaybeUninit::assume_init`](../../core/mem/maybe-uninit-union/assume-init.md)
- [`mem::MaybeUninit::assume_init_ref`](../../core/mem/maybe-uninit-union/assume-init-ref-and-assume-init-mut.md#assume_init_ref)
- [`ffi::CStr::from_bytes_with_nul_unchecked`](../../core/ffi/cstr-struct/from-bytes-with-nul.md#from_bytes_with_nul_unchecked)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
