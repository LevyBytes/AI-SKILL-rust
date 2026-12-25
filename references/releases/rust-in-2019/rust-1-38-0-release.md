# Rust 1.38.0 (2019-09-26)

## Language

- [The `#[global_allocator]` attribute can now be used in submodules.](https://github.com/rust-lang/rust/pull/62735/)
- [The `#[deprecated]` attribute can now be used on macros.](https://github.com/rust-lang/rust/pull/62042/)

## Compiler

- [Added pipelined compilation support to `rustc`.](https://github.com/rust-lang/rust/pull/62766/) This will
  improve compilation times in some cases. For further information please refer
  to the [_"Evaluating pipelined rustc compilation"_](https://internals.rust-lang.org/t/evaluating-pipelined-rustc-compilation/10199) thread.
- [Added tier 3\* support for the `aarch64-uwp-windows-msvc`, `i686-uwp-windows-gnu`,
  `i686-uwp-windows-msvc`, `x86_64-uwp-windows-gnu`, and
  `x86_64-uwp-windows-msvc` targets.](https://github.com/rust-lang/rust/pull/60260/)
- [Added tier 3 support for the `armv7-unknown-linux-gnueabi` and
  `armv7-unknown-linux-musleabi` targets.](https://github.com/rust-lang/rust/pull/63107/)
- [Added tier 3 support for the `hexagon-unknown-linux-musl` target.](https://github.com/rust-lang/rust/pull/62814/)
- [Added tier 3 support for the `riscv32i-unknown-none-elf` target.](https://github.com/rust-lang/rust/pull/62784/)
- [Upgraded to LLVM 9.](https://github.com/rust-lang/rust/pull/62592/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Libraries

- [`ascii::EscapeDefault` now implements `Clone` and `Display`.](https://github.com/rust-lang/rust/pull/63421/)
- [Derive macros for prelude traits (e.g. `Clone`, `Debug`, `Hash`) are now
  available at the same path as the trait.](https://github.com/rust-lang/rust/pull/63056/) (e.g. The `Clone` derive macro
  is available at `std::clone::Clone`). This also makes all built-in macros
  available in `std`/`core` root. e.g. `std::include_bytes!`.
- [`str::Chars` now implements `Debug`.](https://github.com/rust-lang/rust/pull/63000/)
- [`slice::{concat, connect, join}` now accepts `&[T]` in addition to `&T`.](https://github.com/rust-lang/rust/pull/62528/)
- [`*const T` and `*mut T` now implement `marker::Unpin`.](https://github.com/rust-lang/rust/pull/62583/)
- [`Arc<[T]>` and `Rc<[T]>` now implement `FromIterator<T>`.](https://github.com/rust-lang/rust/pull/61953/)
- [Added euclidean remainder and division operations (`div_euclid`,
  `rem_euclid`) to all numeric primitives.](https://github.com/rust-lang/rust/pull/61884/) Additionally `checked`,
  `overflowing`, and `wrapping` versions are available for all
  integer primitives.
- [`thread::AccessError` now implements `Clone`, `Copy`, `Eq`, `Error`, and
  `PartialEq`.](https://github.com/rust-lang/rust/pull/61491/)
- [`iter::{StepBy, Peekable, Take}` now implement `DoubleEndedIterator`.](https://github.com/rust-lang/rust/pull/61457/)

## Stabilized APIs

- [`<*const T>::cast`](../../core/primitive-types/pointer-type/casting/cast-and-try-cast-aligned.md)
- [`<*mut T>::cast`](../../core/primitive-types/pointer-type/casting/cast-and-try-cast-aligned.md)
- [`Duration::as_secs_f32`](../../core/duration-struct/as-secs-and-as-millis-floats.md#as_secs_f32)
- [`Duration::as_secs_f64`](../../core/duration-struct/as-secs-and-as-millis-floats.md#as_secs_f64)
- [`Duration::div_f32`](../../core/duration-struct/div-f64-and-div-f32.md#div_f32)
- [`Duration::div_f64`](../../core/duration-struct/div-f64-and-div-f32.md#div_f64)
- [`Duration::from_secs_f32`](../../core/duration-struct/from-secs-f32-and-try-from-secs-f32.md#from_secs_f32)
- [`Duration::from_secs_f64`](../../core/duration-struct/from-secs-f64-and-try-from-secs-f64.md#from_secs_f64)
- [`Duration::mul_f32`](../../core/duration-struct/mul-f64-and-mul-f32.md#mul_f32)
- [`Duration::mul_f64`](../../core/duration-struct/mul-f64-and-mul-f32.md#mul_f64)
- [`any::type_name`](../../core/any/type-name-and-type-name-of-val.md)

## Cargo

- [Added pipelined compilation support to `cargo`.](https://github.com/rust-lang/cargo/pull/7143/)
- [You can now pass the `--features` option multiple times to enable
  multiple features.](https://github.com/rust-lang/cargo/pull/7084/)

## Rustdoc

- [Documentation on `pub use` statements is prepended to the documentation of the re-exported item](https://github.com/rust-lang/rust/pull/63048)

## Misc

- [`rustc` will now warn about some incorrect uses of
  `mem::{uninitialized, zeroed}` that are known to cause undefined behaviour.](https://github.com/rust-lang/rust/pull/63346/)

## Compatibility Notes

- The [`x86_64-unknown-uefi` platform can not be built](https://github.com/rust-lang/rust/issues/62785/) with rustc
  1.38.0.
- The [`armv7-unknown-linux-gnueabihf` platform is known to have
  issues](https://github.com/rust-lang/rust/issues/62896/) with certain crates such as libc.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
