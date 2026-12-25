# Rust 1.84.0 (2025-01-09)

## Language

- [Allow `#[deny]` inside `#[forbid]` as a no-op](https://github.com/rust-lang/rust/pull/121560/)
- [Show a warning when `-Ctarget-feature` is used to toggle features that can lead to unsoundness due to ABI mismatches](https://github.com/rust-lang/rust/pull/129884)
- [Use the next-generation trait solver in coherence](https://github.com/rust-lang/rust/pull/130654)
- [Allow coercions to drop the principal of trait objects](https://github.com/rust-lang/rust/pull/131857)
- [Support `/` as the path separator for `include!()` in all cases on Windows](https://github.com/rust-lang/rust/pull/125205)
- [Taking a raw ref (`raw (const|mut)`) of a deref of a pointer (`*ptr`) is now safe](https://github.com/rust-lang/rust/pull/129248)
- [Stabilize s390x inline assembly](https://github.com/rust-lang/rust/pull/131258)
- [Stabilize Arm64EC inline assembly](https://github.com/rust-lang/rust/pull/131781)
- [Lint against creating pointers to immediately dropped temporaries](https://github.com/rust-lang/rust/pull/128985)
- [Execute drop glue when unwinding in an `extern "C"` function](https://github.com/rust-lang/rust/pull/129582)

## Compiler

- [Add `--print host-tuple` flag to print the host target tuple and affirm the "target tuple" terminology over "target triple"](https://github.com/rust-lang/rust/pull/125579)
- [Declaring functions with a calling convention not supported on the current target now triggers a hard error](https://github.com/rust-lang/rust/pull/129935)
- [Set up indirect access to external data for `loongarch64-unknown-linux-{musl,ohos}`](https://github.com/rust-lang/rust/pull/131583)
- [Enable XRay instrumentation for LoongArch Linux targets](https://github.com/rust-lang/rust/pull/131818)
- [Extend the `unexpected_cfgs` lint to also warn in external macros](https://github.com/rust-lang/rust/pull/132577)
- [Stabilize WebAssembly `multivalue`, `reference-types`, and `tail-call` target features](https://github.com/rust-lang/rust/pull/131080)
- [Added Tier 2 support for the `wasm32v1-none` target](https://github.com/rust-lang/rust/pull/131487)

## Libraries

- [Implement `From<&mut {slice}>` for `Box/Rc/Arc<{slice}>`](https://github.com/rust-lang/rust/pull/129329)
- [Move `<float>::copysign`, `<float>::abs`, `<float>::signum` to `core`](https://github.com/rust-lang/rust/pull/131304)
- [Add `LowerExp` and `UpperExp` implementations to `NonZero`](https://github.com/rust-lang/rust/pull/131377)
- [Implement `FromStr` for `CString` and `TryFrom<CString>` for `String`](https://github.com/rust-lang/rust/pull/130608)
- [`std::os::darwin` has been made public](https://github.com/rust-lang/rust/pull/123723)

## Stabilized APIs

- [`Ipv6Addr::is_unique_local`](../../core/net/ipv6-addr-struct/is-unique-local.md)
- [`Ipv6Addr::is_unicast_link_local`](../../core/net/ipv6-addr-struct/is-unicast-link-local.md)
- [`core::ptr::with_exposed_provenance`](../../core/ptr/with-exposed-provenance.md)
- [`core::ptr::with_exposed_provenance_mut`](../../core/ptr/with-exposed-provenance.md)
- [`<ptr>::addr`](../../core/primitive-types/pointer-type/address-and-alignment/addr.md)
- [`<ptr>::expose_provenance`](../../core/primitive-types/pointer-type/address-and-alignment/expose-provenance.md)
- [`<ptr>::with_addr`](../../core/primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md)
- [`<ptr>::map_addr`](../../core/primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md)
- [`<int>::isqrt`](../../core/primitive-types/integer-types/powers-roots-and-logarithms/isqrt-and-checked-isqrt.md#isqrt)
- [`<int>::checked_isqrt`](../../core/primitive-types/integer-types/powers-roots-and-logarithms/isqrt-and-checked-isqrt.md#checked_isqrt)
- [`<uint>::isqrt`](../../core/primitive-types/integer-types/powers-roots-and-logarithms/isqrt-and-checked-isqrt.md)
- [`NonZero::isqrt`](../../core/num/non-zero-struct/integer-methods/isqrt.md)
- [`core::ptr::without_provenance`](../../core/ptr/without-provenance.md)
- [`core::ptr::without_provenance_mut`](../../core/ptr/without-provenance.md)
- [`core::ptr::dangling`](../../core/ptr/dangling-and-dangling-mut.md)
- [`core::ptr::dangling_mut`](../../core/ptr/dangling-and-dangling-mut.md)
- [`Pin::as_deref_mut`](../../core/pin/pin-struct/as-ref-as-mut-as-deref-mut-and-into-ref.md#as_deref_mut)

These APIs are now stable in const contexts

- [`AtomicBool::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicBool.html#method.from_ptr)
- [`AtomicPtr::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicPtr.html#method.from_ptr)
- [`AtomicU8::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU8.html#method.from_ptr)
- [`AtomicU16::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU16.html#method.from_ptr)
- [`AtomicU32::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.from_ptr)
- [`AtomicU64::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU64.html#method.from_ptr)
- [`AtomicUsize::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.from_ptr)
- [`AtomicI8::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI8.html#method.from_ptr)
- [`AtomicI16::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI16.html#method.from_ptr)
- [`AtomicI32::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI32.html#method.from_ptr)
- [`AtomicI64::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicI64.html#method.from_ptr)
- [`AtomicIsize::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicIsize.html#method.from_ptr)
- [`<ptr>::is_null`](../../core/primitive-types/pointer-type/null-and-references/is-null.md)
- [`<ptr>::as_ref`](../../core/primitive-types/pointer-type/null-and-references/as-ref-on-mut-pointers.md)
- [`<ptr>::as_mut`](../../core/primitive-types/pointer-type/null-and-references/as-mut.md)
- [`Pin::new`](../../core/pin/pin-struct/new-and-into-inner.md#new)
- [`Pin::new_unchecked`](../../core/pin/pin-struct/new-unchecked.md)
- [`Pin::get_ref`](../../core/primitive-types/reference-type/get-ref-on-pin.md)
- [`Pin::into_ref`](../../core/primitive-types/reference-type/into-ref-on-pin.md)
- [`Pin::get_mut`](../../core/primitive-types/reference-type/get-mut-and-get-unchecked-mut-on-pin.md#get_mut)
- [`Pin::get_unchecked_mut`](../../core/primitive-types/reference-type/get-mut-and-get-unchecked-mut-on-pin.md#get_unchecked_mut)
- [`Pin::static_ref`](../../core/primitive-types/reference-type/static-ref-and-static-mut-on-pin.md#static_ref)
- [`Pin::static_mut`](../../core/primitive-types/reference-type/static-ref-and-static-mut-on-pin.md#static_mut)

## Cargo

- [Stabilize MSRV-aware resolver config](https://github.com/rust-lang/cargo/pull/14639/)
- [Stabilize resolver v3](https://github.com/rust-lang/cargo/pull/14754/)

## Rustdoc

- [rustdoc-search: improve type-driven search](https://github.com/rust-lang/rust/pull/127589)

## Compatibility Notes

- [Enable by default the `LSX` target feature for LoongArch Linux targets](https://github.com/rust-lang/rust/pull/132140)
- [The unstable `-Zprofile` flag (“gcov-style” coverage instrumentation) has been removed.](https://github.com/rust-lang/rust/pull/131829) This does not affect the stable flags for coverage instrumentation (`-Cinstrument-coverage`) and profile-guided optimization (`-Cprofile-generate`, `-Cprofile-use`), which are unrelated and remain available.
- Support for the target named `wasm32-wasi` has been removed as the target is now named `wasm32-wasip1`. This completes the [transition](https://github.com/rust-lang/compiler-team/issues/607) [plan](https://github.com/rust-lang/compiler-team/issues/695) for this target following [the introduction of `wasm32-wasip1`](https://github.com/rust-lang/rust/pull/120468) in Rust 1.78. Compiler warnings on [use of `wasm32-wasi`](https://github.com/rust-lang/rust/pull/126662) introduced in Rust 1.81 are now gone as well as the target is removed.
- [The syntax `&pin (mut|const) T` is now parsed as a type which in theory could affect macro expansion results in some edge cases](https://github.com/rust-lang/rust/pull/130635#issuecomment-2375462821)
- [Legacy syntax for calling `std::arch` functions is no longer permitted to declare items or bodies (such as closures, inline consts, or async blocks).](https://github.com/rust-lang/rust/pull/130443#issuecomment-2445678945)
- [Declaring functions with a calling convention not supported on the current target now triggers a hard error](https://github.com/rust-lang/rust/pull/129935)
- [The next-generation trait solver is now enabled for coherence, fixing multiple soundness issues](https://github.com/rust-lang/rust/pull/130654)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
