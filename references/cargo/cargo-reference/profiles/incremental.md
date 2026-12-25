# `incremental` profile setting: reusing earlier compilation results

The `incremental` setting controls the [`-C incremental` flag](../../../compiler/command-line-arguments/codegen-options/opt-level-codegen-units-vectorizing-and-incremental.md#incremental) which controls
whether or not incremental compilation is enabled. Incremental compilation
causes `rustc` to save additional information to disk which will be reused
when recompiling the crate, improving re-compile times. The additional
information is stored in the `target` directory.

The valid options are:

* `true`: enabled
* `false`: disabled

Incremental compilation is only used for workspace members and "path"
dependencies.

The incremental value can be overridden globally with the `CARGO_INCREMENTAL`
[environment variable](../environment-variables/variables-cargo-reads.md) or the [`build.incremental`](../configuration/compiler-settings/build-jobs-and-incremental.md#buildincremental) config variable.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#incremental).
