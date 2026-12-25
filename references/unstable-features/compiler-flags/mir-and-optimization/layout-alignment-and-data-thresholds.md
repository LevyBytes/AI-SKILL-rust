# `-Z randomize-layout`, `-Z min-function-alignment`, `-Z large-data-threshold` and `-Z small-data-threshold`

## `randomize-layout`

The tracking issue for this feature is: [#106764](https://github.com/rust-lang/rust/issues/106764).

The `-Zrandomize-layout` flag changes the layout algorithm for `repr(Rust)` types defined in the current crate from its normal
optimization goals to pseudorandomly rearranging fields within the degrees of freedom provided by the largely unspecified
default representation. This also affects type sizes and padding.
Downstream instantiations of generic types defined in a crate with randomization enabled will also be randomized.

It can be used to find unsafe code that accidentally relies on unspecified behavior.

Randomization is not guaranteed to use a different permutation for each compilation session.
`-Zlayout-seed=<u64>` can be used to supply additional entropy.

Randomization only approximates the intended freedom of repr(Rust). Sometimes two distinct types may still consistently
result in the same layout due to limitations of the current implementation. Randomization may become
more aggressive over time as our coverage of the available degrees of freedoms improves.
Corollary: Randomization is not a safety oracle. Two struct layouts being observably the same under different layout seeds
on the current compiler version does not guarantee that future compiler versions won't give them distinct layouts.

Randomization may also become less aggressive in the future if additional guarantees get added to the default layout.

## `min-function-alignment`

The tracking issue for this feature is: https://github.com/rust-lang/rust/issues/82232.

The `-Zmin-function-alignment=<align>` flag specifies the minimum alignment of functions for which code is generated.
The `align` value must be a power of 2, other values are rejected.

Note that `-Zbuild-std` (or similar) is required to apply this minimum alignment to standard library functions.
By default, these functions come precompiled and their alignments won't respect the `min-function-alignment` flag.

This flag is equivalent to:

- `-fmin-function-alignment` for [GCC](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html#index-fmin-function-alignment_003dn)
- `-falign-functions` for [Clang](https://clang.llvm.org/docs/ClangCommandLineReference.html#cmdoption-clang1-falign-functions)

The specified alignment is a minimum. A higher alignment can be specified for specific functions by using the [`align(...)`](https://github.com/rust-lang/rust/issues/82232) feature and annotating the function with a `#[align(<align>)]` attribute. The attribute's value is ignored when it is lower than the value passed to `min-function-alignment`.

There are two additional edge cases for this flag:

- targets have a minimum alignment for functions (e.g. on x86_64 the lowest that LLVM generates is 16 bytes).
    A `min-function-alignment` value lower than the target's minimum has no effect.
- the maximum alignment supported by rust (and LLVM) is `2^29`. Trying to set a higher value results in an error.

## `large-data-threshold`

This flag controls the threshold for static data to be placed in large data
sections when using the `medium` code model on x86-64.

When using `-Ccode-model=medium`, static data smaller than this threshold will
use RIP-relative addressing (32-bit offsets), while larger data will use
absolute 64-bit addressing. This allows the compiler to generate more efficient
code for smaller data while still supporting data larger than 2GB.

The default threshold is 65536 bytes (64KB) if not specified.

### Example

```sh
rustc -Ccode-model=medium -Zlarge-data-threshold=1024 main.rs
```

This sets the threshold to 1KB, meaning only data smaller than 1024 bytes will
use RIP-relative addressing.

### Platform Support

This flag is only effective on x86-64 targets when using `-Ccode-model=medium`.
On other architectures or with other code models, this flag has no effect.

## `small-data-threshold`

This flag controls the maximum static variable size that may be included in the
"small data sections" (.sdata, .sbss) supported by some architectures (RISCV,
MIPS, M68K, Hexagon).  Can be set to `0` to disable the use of small data
sections.

Target support is indicated by the `small_data_threshold_support` target
option which can be:

- `none` (`SmallDataThresholdSupport::None`) for no support
- `default-for-arch` (`SmallDataThresholdSupport::DefaultForArch`) which
  is automatically translated into an appropriate value for the target.
- `llvm-module-flag=<flag_name>`
  (`SmallDataThresholdSupport::LlvmModuleFlag`) for specifying the
  threshold via an LLVM module flag
- `llvm-arg=<arg_name>` (`SmallDataThresholdSupport::LlvmArg`) for
  specifying the threshold via an LLVM argument.

Source: [`randomize-layout`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/randomize-layout.html), [`min-function-alignment`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/min-function-alignment.html), [`large-data-threshold`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/large-data-threshold.html), [`small-data-threshold`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/small-data-threshold.html).
