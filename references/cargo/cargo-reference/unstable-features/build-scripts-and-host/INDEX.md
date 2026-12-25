# Unstable: build scripts and host targets

- Open when a `metabuild` list of build dependencies should replace a handwritten `build.rs`. [Metabuild: declarative build scripts](metabuild.md).
- Open when `package.build` should be an array of files, and code reads each script's directory through `<script-name>_OUT_DIR`. [Multiple build scripts in one package](multiple-build-scripts.md).
- Open when dependent scripts should read `CARGO_DEP_<dep>_<key>` from a package that links no native library. [Any build script metadata: `cargo::metadata` without `links`](any-build-script-metadata.md).
- Open when build scripts and proc macros need their own linker or `rustflags` through a `[host]` table while cross compiling. [`target-applies-to-host` and `host-config`: flags for host artifacts](host-config-and-target-applies-to-host.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
