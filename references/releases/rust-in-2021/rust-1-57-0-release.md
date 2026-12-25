# Rust 1.57.0 (2021-12-02)

## Language

- [Macro attributes may follow `#[derive]` and will see the original (pre-`cfg`) input.](https://github.com/rust-lang/rust/pull/87220/)
- [Accept curly-brace macros in expressions, like `m!{ .. }.method()` and `m!{ .. }?`.](https://github.com/rust-lang/rust/pull/88690/)
- [Allow panicking in constant evaluation.](https://github.com/rust-lang/rust/pull/89508/)
- [Ignore derived `Clone` and `Debug` implementations during dead code analysis.](https://github.com/rust-lang/rust/pull/85200/)

## Compiler

- [Create more accurate debuginfo for vtables.](https://github.com/rust-lang/rust/pull/89597/)
- [Add `armv6k-nintendo-3ds` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88529/)
- [Add `armv7-unknown-linux-uclibceabihf` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88952/)
- [Add `m68k-unknown-linux-gnu` at Tier 3\*.](https://github.com/rust-lang/rust/pull/88321/)
- [Add SOLID targets at Tier 3\*:](https://github.com/rust-lang/rust/pull/86191/) `aarch64-kmc-solid_asp3`, `armv7a-kmc-solid_asp3-eabi`, `armv7a-kmc-solid_asp3-eabihf`

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [Avoid allocations and copying in `Vec::leak`](https://github.com/rust-lang/rust/pull/89337/)
- [Add `#[repr(i8)]` to `Ordering`](https://github.com/rust-lang/rust/pull/89507/)
- [Optimize `File::read_to_end` and `read_to_string`](https://github.com/rust-lang/rust/pull/89582/)
- [Update to Unicode 14.0](https://github.com/rust-lang/rust/pull/89614/)
- [Many more functions are marked `#[must_use]`](https://github.com/rust-lang/rust/issues/89692/), producing a warning
  when ignoring their return value. This helps catch mistakes such as expecting
  a function to mutate a value in place rather than return a new value.

## Stabilised APIs

- [`[T; N]::as_mut_slice`](../../core/primitive-types/array-type/as-slice-and-as-mut-slice.md#as_mut_slice)
- [`[T; N]::as_slice`](../../core/primitive-types/array-type/as-slice-and-as-mut-slice.md#as_slice)
- [`collections::TryReserveError`](../../alloc/collections/try-reserve-error-struct.md)
- [`HashMap::try_reserve`](../../std/collections/hash-map/hash-map-struct/capacity-reserve-and-try-reserve.md#try_reserve)
- [`HashSet::try_reserve`](../../std/collections/hash-set/hash-set-struct/capacity-reserve-and-try-reserve.md#try_reserve)
- [`String::try_reserve`](../../alloc/string/string-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve)
- [`String::try_reserve_exact`](../../alloc/string/string-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve_exact)
- [`Vec::try_reserve`](../../alloc/vec/vec-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve)
- [`Vec::try_reserve_exact`](../../alloc/vec/vec-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve_exact)
- [`VecDeque::try_reserve`](../../alloc/collections/vec-deque/vec-deque-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve)
- [`VecDeque::try_reserve_exact`](../../alloc/collections/vec-deque/vec-deque-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve_exact)
- [`Iterator::map_while`](../../core/iter/iterator-trait/adapting/map-while.md)
- [`iter::MapWhile`](../../core/iter/adapter-types/take-take-while-and-map-while-structs.md)
- [`proc_macro::is_available`](../../compiler-crates/proc-macro/is-available-function.md)
- [`Command::get_program`](../../std/process/command-struct/get-program-and-get-args.md#get_program)
- [`Command::get_args`](../../std/process/command-struct/get-program-and-get-args.md#get_args)
- [`Command::get_envs`](../../std/process/command-struct/get-envs-and-get-resolved-envs.md#get_envs)
- [`Command::get_current_dir`](../../std/process/command-struct/current-dir-and-get-current-dir.md#get_current_dir)
- [`CommandArgs`](../../std/process/command-args-struct.md)
- [`CommandEnvs`](../../std/process/command-envs-and-command-resolved-envs.md)

These APIs are now usable in const contexts:

- [`hint::unreachable_unchecked`](../../core/hint/unreachable-unchecked-function.md)

## Cargo

- [Stabilize custom profiles](https://github.com/rust-lang/cargo/pull/9943/)

## Compatibility notes

- [Ignore derived `Clone` and `Debug` implementations during dead code analysis.](https://github.com/rust-lang/rust/pull/85200/)
  This will break some builds that set `#![deny(dead_code)]`.

## Internal changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [Added an experimental backend for codegen with `libgccjit`.](https://github.com/rust-lang/rust/pull/87260/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
