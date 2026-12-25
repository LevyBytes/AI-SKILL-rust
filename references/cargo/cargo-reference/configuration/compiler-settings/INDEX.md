# Compiler settings: `[build]`, `[target]`, `[profile]` and `[env]`

- Open when limiting how many compiler processes run at once, or when switching incremental compilation for all profiles. [`[build]` table: `build.jobs`, `build.incremental` and the unused `build.pipelining`](build-jobs-and-incremental.md).
- Open when a build should fail on lint warnings, or should hide them. [`build.warnings`: allow or deny lint warnings in local packages](build-warnings.md).
- Open when another compiler binary or a wrapper program should run in place of `rustc`, for everything or only for workspace members. [`build.rustc`, `build.rustc-wrapper`, `build.rustc-workspace-wrapper` and `build.rustdoc`](build-rustc-wrapper-and-rustdoc.md).
- Open when a project should always cross compile, for one or several target tuples, without passing `--target`. [`build.target`: the default platform to compile for](build-target.md).
- Open when final artifacts and intermediate files should go to another disk, a shared folder or a per-workspace path template. [`build.target-dir` and `build.build-dir`: where output is written](build-target-dir-and-build-dir.md).
- Open when flags must reach every `rustc` or `rustdoc` call, or when `RUSTFLAGS`, `target.*.rustflags` and `build.rustflags` seem to ignore each other. [`build.rustflags` and `build.rustdocflags`: extra compiler flags](build-rustflags-and-rustdocflags.md).
- Open when a tool that reads the `.d` files cannot work with absolute paths. [`build.dep-info-basedir`: relative paths in dep-info files](build-dep-info-basedir.md).
- Open when build scripts and compiler calls need a value such as `OPENSSL_DIR`, with `force` or `relative` where required. [`[env]`: environment variables for builds and `cargo run`](env-table.md).
- Open when a profile should be changed for one machine or by a `CARGO_PROFILE_*` variable, not in `Cargo.toml`. [`[profile]` table in configuration, with `build-override` and `package` sub-tables](profile-table-and-overrides.md).
- Open when looking up the variable for one setting, such as `CARGO_PROFILE_<name>_LTO`, `_DEBUG`, `_OPT_LEVEL`, `_PANIC` or `_STRIP`. [`profile.<name>.*` keys with their types and environment variables](profile-setting-keys.md).
- Open when cross compiling needs its own linker, or when `cargo run` and `cargo test` should start binaries through an emulator. [`[target]` table: `linker`, `runner` and the unused `ar`, per tuple or `cfg`](target-linker-and-runner.md).
- Open when compiler or documentation flags apply to one platform only. [`target.<tuple>.rustflags`, `target.<cfg>.rustflags` and the `rustdocflags` keys](target-rustflags-and-rustdocflags.md).
- Open when a native library is already built and its `rustc-link-lib` and search path should be given directly. [`target.<tuple>.<links>`: values that replace a build script](target-links-override.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
