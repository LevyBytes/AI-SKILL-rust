# Profiles

- Open when adding a `[profile.release]` table, or when a profile in a dependency or workspace member is ignored. [Profiles: the built-in ones and where to change them](defining-and-changing-profiles.md).
- Open when trading compile time against speed or binary size, for example with `opt-level = "z"`, thin LTO or a single codegen unit. [Profile settings for optimization: `opt-level`, `lto` and `codegen-units`](opt-level-lto-and-codegen-units.md).
- Open when choosing how much debug info a build has, such as line tables for backtraces, whether it goes to a separate file, and whether symbols are removed. [Debug information settings: `debug`, `split-debuginfo` and `strip`](debug-split-debuginfo-and-strip.md).
- Open when `debug_assert!` or integer overflow panics should be on in release builds or off in development builds. [Runtime check settings: `debug-assertions` and `overflow-checks`](debug-assertions-and-overflow-checks.md).
- Open when choosing between `unwind` and `abort` for a profile, or asking which targets ignore the choice. [`panic` profile setting: unwind or abort](panic.md).
- Open when enabling or disabling incremental compilation for one profile, or asking which crates it covers. [`incremental` profile setting: reusing earlier compilation results](incremental.md).
- Open when an executable should record where to find its dynamic libraries through `-C rpath`. [`rpath` profile setting: library search paths in the binary](rpath.md).
- Open when checking which optimization level, debug info or panic strategy a build uses without any changes. [Default profiles: settings of `dev`, `debug`, `release`, `test` and `bench`](default-settings-of-built-in-profiles.md).
- Open when `build-override` defaults explain a slow proc macro or a missing backtrace in a build script. [Build dependencies: why scripts and proc macros are not optimized by default](build-dependency-defaults.md).
- Open when a third build mode is needed, such as a release build with debug info, and its output directory has to be found. [Custom profiles with `inherits`](custom-profiles.md).
- Open when checking what `cargo test`, `cargo install` or `--release` selects, and how `--profile` changes it. [Profile selection: which profile each command uses](profile-selection.md).
- Open when a single slow dependency should be optimized in development builds, or when generic code ignores such a setting. [Overrides of a profile for one package or for build-time crates](overrides.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
