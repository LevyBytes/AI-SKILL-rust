# Rust 1.60.0 (2022-04-07)

## Language

- [Stabilize `#[cfg(panic = "...")]` for either `"unwind"` or `"abort"`.](https://github.com/rust-lang/rust/pull/93658)
- [Stabilize `#[cfg(target_has_atomic = "...")]` for each integer size and `"ptr"`.](https://github.com/rust-lang/rust/pull/93824)

## Compiler

- [Enable combining `+crt-static` and `relocation-model=pic` on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/86374)
- [Fixes wrong `unreachable_pub` lints on nested and glob public reexport](https://github.com/rust-lang/rust/pull/87487)
- [Stabilize `-Z instrument-coverage` as `-C instrument-coverage`](https://github.com/rust-lang/rust/pull/90132)
- [Stabilize `-Z print-link-args` as `--print link-args`](https://github.com/rust-lang/rust/pull/91606)
- [Add new Tier 3 target `mips64-openwrt-linux-musl`\*](https://github.com/rust-lang/rust/pull/92300)
- [Add new Tier 3 target `armv7-unknown-linux-uclibceabi` (softfloat)\*](https://github.com/rust-lang/rust/pull/92383)
- [Fix invalid removal of newlines from doc comments](https://github.com/rust-lang/rust/pull/92357)
- [Add kernel target for RustyHermit](https://github.com/rust-lang/rust/pull/92670)
- [Deny mixing bin crate type with lib crate types](https://github.com/rust-lang/rust/pull/92933)
- [Make rustc use `RUST_BACKTRACE=full` by default](https://github.com/rust-lang/rust/pull/93566)
- [Upgrade to LLVM 14](https://github.com/rust-lang/rust/pull/93577)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [Guarantee call order for `sort_by_cached_key`](https://github.com/rust-lang/rust/pull/89621)
- [Improve `Duration::try_from_secs_f32`/`f64` accuracy by directly processing exponent and mantissa](https://github.com/rust-lang/rust/pull/90247)
- [Make `Instant::{duration_since, elapsed, sub}` saturating](https://github.com/rust-lang/rust/pull/89926)
- [Remove non-monotonic clocks workarounds in `Instant::now`](https://github.com/rust-lang/rust/pull/89926)
- [Make `BuildHasherDefault`, `iter::Empty` and `future::Pending` covariant](https://github.com/rust-lang/rust/pull/92630)

## Stabilized APIs

- [`Arc::new_cyclic`](../../alloc/sync/arc-struct/construction/new-cyclic.md)
- [`Rc::new_cyclic`](../../alloc/rc/rc-struct/construction/new-cyclic.md)
- [`slice::EscapeAscii`](../../core/slice/escape-ascii-struct.md)
- [`<[u8]>::escape_ascii`](../../core/primitive-types/slice-type/ascii-and-utf8/escape-ascii.md)
- [`u8::escape_ascii`](../../core/primitive-types/integer-types/ascii/escape-ascii.md)
- [`Vec::spare_capacity_mut`](../../alloc/vec/vec-struct/raw-parts/spare-capacity-mut-and-split-at-spare-mut.md#spare_capacity_mut)
- [`MaybeUninit::assume_init_drop`](../../core/mem/maybe-uninit-union/assume-init-drop.md)
- [`MaybeUninit::assume_init_read`](../../core/mem/maybe-uninit-union/assume-init-read.md)
- [`i8::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`i16::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`i32::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`i64::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`i128::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`isize::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md)
- [`u8::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`u16::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`u32::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`u64::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`u128::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`usize::abs_diff`](../../core/primitive-types/integer-types/arithmetic/abs-diff-and-checked-signed-diff.md#abs_diff)
- [`Display for io::ErrorKind`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`From<u8> for ExitCode`](../../std/process/exit-code-struct/exit-code-struct.md)
- [`Not for !` (the "never" type)](../../core/primitive-types/never-type/never-type.md)
- [_Op_`Assign<$t> for Wrapping<$t>`](../../core/num/wrapping-struct/wrapping-struct.md)
- [`arch::is_aarch64_feature_detected!`](../../std/cpu-feature-detection-macros/is-aarch64-feature-detected-macro.md)

## Cargo

- [Port cargo from `toml-rs` to `toml_edit`](https://github.com/rust-lang/cargo/pull/10086)
- [Stabilize `-Ztimings` as `--timings`](https://github.com/rust-lang/cargo/pull/10245)
- [Stabilize namespaced and weak dependency features.](https://github.com/rust-lang/cargo/pull/10269)
- [Accept more `cargo:rustc-link-arg-*` types from build script output.](https://github.com/rust-lang/cargo/pull/10274)
- [cargo-new should not add ignore rule on Cargo.lock inside subdirs](https://github.com/rust-lang/cargo/pull/10379)

## Misc

- [Ship docs on Tier 2 platforms by reusing the closest Tier 1 platform docs](https://github.com/rust-lang/rust/pull/92800)
- [Drop rustc-docs from complete profile](https://github.com/rust-lang/rust/pull/93742)
- [bootstrap: tidy up flag handling for llvm build](https://github.com/rust-lang/rust/pull/93918)

## Compatibility Notes

- [Remove compiler-rt linking hack on Android](https://github.com/rust-lang/rust/pull/83822)
- [Mitigations for platforms with non-monotonic clocks have been removed from
  `Instant::now`](https://github.com/rust-lang/rust/pull/89926). On platforms that don't provide monotonic clocks, an
  instant is not guaranteed to be greater than an earlier instant anymore.
- [`Instant::{duration_since, elapsed, sub}` do not panic anymore on underflow,
  saturating to `0` instead](https://github.com/rust-lang/rust/pull/89926). In the real world the panic happened mostly
  on platforms with buggy monotonic clock implementations rather than catching
  programming errors like reversing the start and end times. Such programming
  errors will now result in `0` rather than a panic.
- In a future release we're planning to increase the baseline requirements for
  the Linux kernel to version 3.2, and for glibc to version 2.17. We'd love
  your feedback in [PR #95026](https://github.com/rust-lang/rust/pull/95026).

## Internal Changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [Switch all libraries to the 2021 edition](https://github.com/rust-lang/rust/pull/92068)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
