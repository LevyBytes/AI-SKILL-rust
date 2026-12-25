# Debuginfo tests: the `repr` command, debugger versions and Windows setup

The `repr $VAR_NAME` command is intercepted by special logic that uses the debuggers' API to inspect
data that isn't reflected in the variable's printed output.
The variable in memory is compared against input data stored in
`tests/debuginfo/<test_name>/input/<debugger>_input/<target_group>.json` and
provides detailed error messages on failure.

> [!IMPORTANT]
> `-repr` directives **are** compatible with the `--bless` option, unlike `-command`/`-check`.
> `--bless`-ing a file with `-repr` commands will automatically create/update the appropriate
> target's input data file.

The implementation details of this command are further described in
[the Testing section of the Debug Info chapter](../../../mir-to-binaries/debug-info/debug-info-tests/what-the-tests-check.md).

The following [directives](test-directives/directive-syntax-and-listing.md) are available to disable a test based on
the debugger currently being used:

- `min-cdb-version: 10.0.18317.1001` - ignores the test if the version of cdb
  is below the given version
- `min-gdb-version: 8.2` - ignores the test if the version of gdb is below the given version
- `ignore-gdb-version: 9.2` - ignores the test if the version of gdb is equal
  to the given version
- `ignore-gdb-version: 7.11.90 - 8.0.9` - ignores the test if the version of
  gdb is in a range (inclusive)
- `min-apple-lldb-version: 1703.0.236.21`/`min-llvm-lldb-version: 21.1.0` - ignores the test if the
  version of lldb is below the given version.
  Note: Apple's fork of LLDB (distributed with Xcode) uses a different versioning scheme that is not
  easily mappable to LLVM's LLDB version numbers.
  As such, the version gates are specified by vendor.
  Further info on manually checking version equivalence is available [here](../../../mir-to-binaries/debug-info/debug-info-tests/lldb-versioning.md#lldb-versioning)
- `rust-lldb` - ignores the test if lldb is not contain the Rust plugin.
  NOTE: The "Rust" version of LLDB doesn't exist anymore, so this will always be ignored.
  This should probably be removed.

By passing the `--debugger` option to compiletest, you can specify a single debugger to run tests with.
For example, `./x test tests/debuginfo -- --debugger gdb` will only test GDB commands.

> **Note on running lldb debuginfo tests locally with a prebuilt lldb
> distribution**
>
> If you want to run lldb debuginfo tests locally, then currently on Windows it
> is required that:
>
> # LLDB 21
>
> - You have Python 3.10 installed.
> - You have `python310.dll` available in your `PATH` env var. This is not
>   provided by the standard Python installer you obtain from `python.org`; you
>   need to add this to `PATH` manually.
>
> # LLDB 22
>
> - You have Python 3.11 installed.
> - You have `python311.dll` available in your `PATH`.
> - It is recommended that you acquire a Python installation via `pymanager`,
>   which has follow-up installer scripts to help you configure `PATH`.
>
> Otherwise the lldb debuginfo tests can produce crashes in mysterious ways.

> **Note on acquiring `cdb.exe` on Windows 11**
>
> `cdb.exe` is acquired alongside a suitable "Windows 11 SDK" which is part of
> the "Desktop Development with C++" workload profile in a Visual Studio
> installer (e.g. Visual Studio 2022 installer).
>
> **HOWEVER** this is not sufficient by default alone. If you need `cdb.exe`,
> you must go to Installed Apps, find the newest "Windows Software Development
> Kit" (and yes, this can still say `Windows 10.0.22161.3233` even though the OS
> is called Windows 11). You must then click "Modify" -> "Change" and then
> selected "Debugging Tools for Windows" in order to acquire `cdb.exe`.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#debuginfo-tests).
