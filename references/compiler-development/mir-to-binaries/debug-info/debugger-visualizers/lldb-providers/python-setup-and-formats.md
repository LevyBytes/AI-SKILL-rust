# LLDB Python providers: Python version, limits and formats

## LLDB - Python Providers

> NOTE: LLDB's C++<->Python FFI expects a version of Python designated at the time LLDB was
>compiled. LLDB is careful to correspond this version to the minimum in typical Linux and macOS
>distributions, but on Windows there is no easy solution. If you receive an import error regarding
>`_lldb` not existing, a mismatched Python version is likely the cause.
>
> LLDB is considering solutions this issue. For updates, see
>[this discussion](https://discourse.llvm.org/t/a-minimal-python-install-for-lldb/88658) and [this github issue](https://github.com/llvm/llvm-project/issues/167001)

> NOTE: As of  Nov 2025,
> LLDB's minimum supported Python version is 3.8, with plans to update it to
> 3.9 or 3.10, depending on several outside factors. Scripts should ideally be written with only the
> features available in the minimum supported Python version. Please see [this discussion](https://discourse.llvm.org/t/rfc-upgrading-llvm-s-minimum-required-python-version/88605/) for
> more info.

> NOTE: The path to LLDB's Python package can be located via the CLI command `lldb -P`

LLDB provides 3 mechanisms for customizing output:

* Formats
* Synthetic providers
* Summary providers

## Formats

The official documentation is [here](https://lldb.llvm.org/use/variable.html#type-format).
In short,
formats allow one to set the default print format for primitive types (e.g. print `25u8` as decimal
`25`, hex `0x19`, or binary `00011001`).

Rust will almost always need to override `unsigned char`, `signed char`, `char`, `u8`, and `i8`, to
(unsigned) decimal format.

Source: [`lldb-visualizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-visualizers.md).
