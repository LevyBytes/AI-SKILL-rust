# Cargo 1.95 (2026-04-16): Nightly only

- 🔥 `-Zhost-config`: Add `host.runner` for wrapping host build target executions
  [#16599](https://github.com/rust-lang/cargo/pull/16599)
  [#16674](https://github.com/rust-lang/cargo/pull/16674)
  [#16638](https://github.com/rust-lang/cargo/pull/16638)
  [#16631](https://github.com/rust-lang/cargo/pull/16631)
- `--artifact-dir`: Remove deprecated, unstable `--out-dir`
  [#16608](https://github.com/rust-lang/cargo/pull/16608)
- `-Zbuild-analysis`: Add command field to BuildStarted message
  [#16577](https://github.com/rust-lang/cargo/pull/16577)
- `-Zbuild-dir-new-layout`: Update layout module docs to document new layout
  [#16502](https://github.com/rust-lang/cargo/pull/16502)
- `-Zbuild-dir-new-layout`: store artifact dependencies in build unit directory.
  [#16519](https://github.com/rust-lang/cargo/pull/16519)
- `-Zbuild-dir-new-layout`: Change build script run `output` dir to `stdout` in new build-dir layout
  [#16644](https://github.com/rust-lang/cargo/pull/16644)
  [#16645](https://github.com/rust-lang/cargo/pull/16645)
- `-Zbuild-dir-new-layout`: Reorganize build unit directory layout for new build-dir layout
  [#16542](https://github.com/rust-lang/cargo/pull/16542)
- `-Zcargo-lints`: Add `non_kebab_case_bins` lint
  [#16524](https://github.com/rust-lang/cargo/pull/16524)
  [#16553](https://github.com/rust-lang/cargo/pull/16553)
- `-Zcargo-lints`: Add `missing_lints_inheritance` lint
  [#16588](https://github.com/rust-lang/cargo/pull/16588)
- `-Zcargo-lints`: Add `unused_workspace_package_fields` lint
  [#16585](https://github.com/rust-lang/cargo/pull/16585)
- `-Zcargo-lints`: Add `unused_workspace_dependencies` lint
  [#16571](https://github.com/rust-lang/cargo/pull/16571)
- `-Zcargo-lints`: Add `redundant_homepage` lint
  [#16561](https://github.com/rust-lang/cargo/pull/16561)
  [#16564](https://github.com/rust-lang/cargo/pull/16564)
- `-Zcargo-lints`: Add `redundant_readme` lint
  [#16552](https://github.com/rust-lang/cargo/pull/16552)
- `-Zcargo-lints`: Add `non_*_case_features` lints
  [#16560](https://github.com/rust-lang/cargo/pull/16560)
- `-Zcargo-lints`: Add mutually exclusive `non_{kebab,snake}_case_packages`
  [#16554](https://github.com/rust-lang/cargo/pull/16554)
- `-Zcargo-lints`: show `implicit_minimum_version_req` lint source once per package.
  [#16535](https://github.com/rust-lang/cargo/pull/16535)
- `-Zcargo-lints`: Don't run on-by-default lints when MSRV is too old
  [#16618](https://github.com/rust-lang/cargo/pull/16618)
- `-Zfine-grain-locking`: Fix parallel locking
  [#16659](https://github.com/rust-lang/cargo/pull/16659)
- `-Zhost-config`: `host.linker` should not apply to non host unit
  [#16641](https://github.com/rust-lang/cargo/pull/16641)
- `-Zjson-target-spec`: Add the new `-Zjson-target-spec` flag to assist with
  using custom `.json` target spec files.
  [#16557](https://github.com/rust-lang/cargo/pull/16557)
- `-Zlockfile-path`: Remove `--lockfile-path`
  [#16621](https://github.com/rust-lang/cargo/pull/16621)
- `-Zlockfile-path`: Respect the config in fix, install
  [#16617](https://github.com/rust-lang/cargo/pull/16617)
- `-Zscript`: Load config relative to the script
  [#16620](https://github.com/rust-lang/cargo/pull/16620)
- `-Zscript`: Make the lockfile script-specific independent of build-dir
  [#16619](https://github.com/rust-lang/cargo/pull/16619)
- `-Zscript`: Correct style of help message
  [#16580](https://github.com/rust-lang/cargo/pull/16580)
- `-Zscript`: Show remaining workspace behaviors
  [#16633](https://github.com/rust-lang/cargo/pull/16633)
- `-Ztrim-paths`: use stabilized `-Cremap-path-scope` rustc flag.
  [#16536](https://github.com/rust-lang/cargo/pull/16536)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
