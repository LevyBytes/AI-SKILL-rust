# Variables set while a build script runs

* `CARGO` --- Path to the `cargo` binary performing the build.
* `CARGO_MANIFEST_DIR` --- The directory containing the manifest for the package
  being built (the package containing the build script). Also note that this is
  the value of the current working directory of the build script when it starts.
* `CARGO_MANIFEST_PATH` --- The path to the manifest of your package.
* `CARGO_MANIFEST_LINKS` --- the manifest `links` value.
* `CARGO_MAKEFLAGS` --- Contains parameters needed for Cargo's [jobserver](https://www.gnu.org/software/make/manual/html_node/Job-Slots.html)
  implementation to parallelize subprocesses. Rustc or cargo invocations from
  build.rs can already read `CARGO_MAKEFLAGS`, but GNU Make requires the flags
  to be specified either directly as arguments, or through the `MAKEFLAGS`
  environment variable. Currently Cargo doesn't set the `MAKEFLAGS` variable,
  but it's free for build scripts invoking GNU Make to set it to the contents
  of `CARGO_MAKEFLAGS`.
* `CARGO_FEATURE_<name>` --- For each activated feature of the package being built,
  this environment variable will be present where `<name>` is the name of the
  feature uppercased and having `-` translated to `_`.
* `CARGO_CFG_<cfg>` --- For each [configuration option](../../../language/conditional-compilation/configuration-predicates.md) of the
  package being built, this environment variable will contain the value of the
  configuration, where `<cfg>` is the name of the configuration uppercased and
  having `-` translated to `_`. Boolean configurations are present if they are
  set, and not present otherwise. Configurations with multiple values are
  joined to a single variable with the values delimited by `,`. This includes
  values built-in to the compiler (which can be seen with `rustc --print=cfg`)
  and values set by build scripts and extra flags passed to `rustc` (such as
  those defined in `RUSTFLAGS`). Some examples of what these variables are:
    * `CARGO_CFG_FEATURE` --- Each activated feature of the package being built.
    * `CARGO_CFG_UNIX` --- Set on [unix-like platforms](../../../language/conditional-compilation/target-os-target-family-unix-and-windows.md#unix-and-windows).
    * `CARGO_CFG_WINDOWS` --- Set on [windows-like platforms](../../../language/conditional-compilation/target-os-target-family-unix-and-windows.md#unix-and-windows).
    * `CARGO_CFG_TARGET_FAMILY=unix,wasm` --- The [target family](../../../language/conditional-compilation/target-os-target-family-unix-and-windows.md#target_family).
    * `CARGO_CFG_TARGET_OS=macos` --- The [target operating system](../../../language/conditional-compilation/target-os-target-family-unix-and-windows.md#target_os).
    * `CARGO_CFG_TARGET_ARCH=x86_64` --- The CPU [target architecture](../../../language/conditional-compilation/target-arch-endian-and-pointer-width.md#target_arch).
    * `CARGO_CFG_TARGET_VENDOR=apple` --- The [target vendor](../../../language/conditional-compilation/target-env-target-abi-and-target-vendor.md#target_vendor).
    * `CARGO_CFG_TARGET_ENV=gnu` --- The [target environment](../../../language/conditional-compilation/target-env-target-abi-and-target-vendor.md#target_env) ABI.
    * `CARGO_CFG_TARGET_ABI=eabihf` --- The [target ABI](../../../language/conditional-compilation/target-env-target-abi-and-target-vendor.md#target_abi).
    * `CARGO_CFG_TARGET_POINTER_WIDTH=64` --- The CPU [pointer width](../../../language/conditional-compilation/target-arch-endian-and-pointer-width.md#target_pointer_width).
    * `CARGO_CFG_TARGET_ENDIAN=little` --- The CPU [target endianness](../../../language/conditional-compilation/target-arch-endian-and-pointer-width.md#target_endian).
    * `CARGO_CFG_TARGET_FEATURE=mmx,sse` --- List of CPU [target features](../../../language/conditional-compilation/target-feature.md) enabled.
  > [!NOTE]
  > Different [target tuples](../../appendix-glossary/target-and-test-targets.md#target) have different sets of `cfg` values,
  > hence variables present in one target tuple might not be available in the other.
  >
  > Some cfg values like `test` are not available.
  
  > [!TIP]
  > For a typed API to read these values, consider using the [`build-rs`](https://crates.io/crates/build-rs)
  > crate instead of parsing environment variables manually. Also note that
  > `CARGO_CFG_*` variables should be used instead of the `cfg!` macro or `#[cfg]`
  > attribute in build scripts, those check the *host* platform, not the *target*.
* `OUT_DIR` --- the folder in which all output and intermediate artifacts should
  be placed. This folder is inside the build directory for the package being built,
  and it is unique for the package in question. Cargo does not clean or reset this
  directory between builds, and its contents may persist across rebuilds. Build
  scripts should not assume that `OUT_DIR` is empty, and are responsible for
  managing or cleaning up any files they create.
* `TARGET` --- the target tuple that is being compiled for. Native code should be
  compiled for this tuple. See the [Target Tuple](../../appendix-glossary/target-and-test-targets.md#target) description for more information.
* `HOST` --- the host tuple of the Rust compiler.
* `NUM_JOBS` --- the parallelism specified as the top-level parallelism. This can
  be useful to pass a `-j` parameter to a system like `make`. Note that care
  should be taken when interpreting this environment variable. For historical
  purposes this is still provided but recent versions of Cargo, for example, do
  not need to run `make -j`, and instead can set the `MAKEFLAGS` env var to the
  content of `CARGO_MAKEFLAGS` to activate the use of Cargo's GNU Make compatible
  [jobserver](https://www.gnu.org/software/make/manual/html_node/Job-Slots.html) for sub-make invocations.
* `DEBUG` --- `true` if any [`debug`](../profiles/debug-split-debuginfo-and-strip.md#debug) information will be generated and `false` otherwise.
* `OPT_LEVEL` --- values of the corresponding [`opt-level`](../profiles/opt-level-lto-and-codegen-units.md#opt-level) variable for the profile currently being built.
* `PROFILE` --- `release` for release builds, `debug` for other builds. This is
  determined based on if the [profile](../profiles/defining-and-changing-profiles.md) inherits from the [`dev`](../profiles/default-settings-of-built-in-profiles.md#dev) or
  [`release`](../profiles/default-settings-of-built-in-profiles.md#release) profile. Using this environment variable is not recommended.
  Using other environment variables like `OPT_LEVEL` provide a more correct
  view of the actual settings being used.
* `DEP_<links>_<key>` --- For more information about this set of environment variables,
  see build script documentation about [`links`](../build-scripts/links-key-and-metadata.md).
* `RUSTC`, `RUSTDOC` --- the compiler and documentation generator that Cargo has
  resolved to use, passed to the build script so it might use it as well.
* `RUSTC_WRAPPER` --- the `rustc` wrapper, if any, that Cargo is using. See [`build.rustc-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-wrapper).
* `RUSTC_WORKSPACE_WRAPPER` --- the `rustc` wrapper, if any, that Cargo is using
  for workspace members. See [`build.rustc-workspace-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-workspace-wrapper).
* `RUSTC_LINKER` --- The path to the linker binary that Cargo has resolved to use
  for the current target, if specified. The linker can be changed by editing
  `.cargo/config.toml`; see the documentation about [cargo configuration](../configuration/config-files-and-precedence.md)
  for more information.
* `CARGO_ENCODED_RUSTFLAGS` --- extra flags that Cargo invokes `rustc` with,
  separated by a `0x1f` character (ASCII Unit Separator). See
  [`build.rustflags`](../configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustflags). Note that since Rust 1.55, `RUSTFLAGS` is removed from
  the environment; scripts should use `CARGO_ENCODED_RUSTFLAGS` instead.
* `CARGO_PKG_<var>` --- The package information variables, with the same names and values as are [provided during crate building](variables-set-for-crates.md#environment-variables-cargo-sets-for-crates).

Source: [`environment-variables`](https://doc.rust-lang.org/1.100.1/cargo/reference/environment-variables.html#environment-variables-cargo-sets-for-build-scripts).
