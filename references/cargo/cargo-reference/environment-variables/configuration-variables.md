# Configuration environment variables: the full `CARGO_*` list for config keys

Cargo reads environment variables for some configuration values.
See the [configuration chapter](../configuration/environment-variables.md) for more details.
In summary, the supported environment variables are:

* `CARGO_ALIAS_<name>` --- Command aliases, see [`alias`](../configuration/alias.md).
* `CARGO_BUILD_WARNINGS` --- The effective level of lint warnings for local packages, see [`build.warnings`](../configuration/compiler-settings/build-warnings.md).
* `CARGO_BUILD_JOBS` --- Number of parallel jobs, see [`build.jobs`](../configuration/compiler-settings/build-jobs-and-incremental.md#buildjobs).
* `CARGO_BUILD_RUSTC` --- The `rustc` executable, see [`build.rustc`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc).
* `CARGO_BUILD_RUSTC_WRAPPER` --- The `rustc` wrapper, see [`build.rustc-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-wrapper).
* `CARGO_BUILD_RUSTC_WORKSPACE_WRAPPER` --- The `rustc` wrapper for workspace members only, see [`build.rustc-workspace-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-workspace-wrapper).
* `CARGO_BUILD_RUSTDOC` --- The `rustdoc` executable, see [`build.rustdoc`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustdoc).
* `CARGO_BUILD_TARGET` --- The default target platform, see [`build.target`](../configuration/compiler-settings/build-target.md).
* `CARGO_BUILD_TARGET_DIR` --- The default output directory, see [`build.target-dir`](../configuration/compiler-settings/build-target-dir-and-build-dir.md#buildtarget-dir).
* `CARGO_BUILD_BUILD_DIR` --- The default build directory, see [`build.build-dir`](../configuration/compiler-settings/build-target-dir-and-build-dir.md#buildbuild-dir).
* `CARGO_BUILD_RUSTFLAGS` --- Extra `rustc` flags, see [`build.rustflags`](../configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustflags).
* `CARGO_BUILD_RUSTDOCFLAGS` --- Extra `rustdoc` flags, see [`build.rustdocflags`](../configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustdocflags).
* `CARGO_BUILD_INCREMENTAL` --- Incremental compilation, see [`build.incremental`](../configuration/compiler-settings/build-jobs-and-incremental.md#buildincremental).
* `CARGO_BUILD_DEP_INFO_BASEDIR` --- Dep-info relative directory, see [`build.dep-info-basedir`](../configuration/compiler-settings/build-dep-info-basedir.md).
* `CARGO_CACHE_AUTO_CLEAN_FREQUENCY` --- Configures how often automatic cache cleaning runs, see [`cache.auto-clean-frequency`](../configuration/cache-auto-clean.md#cacheauto-clean-frequency).
* `CARGO_CARGO_NEW_VCS` --- The default source control system with [`cargo new`](../../cargo-commands/package-commands/cargo-new-command.md), see [`cargo-new.vcs`](../configuration/cargo-new-defaults.md#cargo-newvcs).
* `CARGO_CREDENTIAL_ALIAS_<name>` --- Credential provider aliases, see [`credential-alias`](../configuration/network-and-registries/credential-alias.md).
* `CARGO_FUTURE_INCOMPAT_REPORT_FREQUENCY` --- How often we should generate a future incompat report notification, see [`future-incompat-report.frequency`](../configuration/future-incompat-report.md#future-incompat-reportfrequency).
* `CARGO_HTTP_DEBUG` --- Enables HTTP debugging, see [`http.debug`](../configuration/network-and-registries/http-timeouts-and-requests.md#httpdebug).
* `CARGO_HTTP_PROXY` --- Enables HTTP proxy, see [`http.proxy`](../configuration/network-and-registries/http-proxy-and-tls.md#httpproxy).
* `CARGO_HTTP_TIMEOUT` --- The HTTP timeout, see [`http.timeout`](../configuration/network-and-registries/http-timeouts-and-requests.md#httptimeout).
* `CARGO_HTTP_CAINFO` --- The TLS certificate Certificate Authority file, see [`http.cainfo`](../configuration/network-and-registries/http-proxy-and-tls.md#httpcainfo).
* `CARGO_HTTP_PROXY_CAINFO` --- The proxy TLS certificate Certificate Authority file, see [`http.proxy-cainfo`](../configuration/network-and-registries/http-proxy-and-tls.md#httpproxy-cainfo).
* `CARGO_HTTP_CHECK_REVOKE` --- Disables TLS certificate revocation checks, see [`http.check-revoke`](../configuration/network-and-registries/http-proxy-and-tls.md#httpcheck-revoke).
* `CARGO_HTTP_SSL_VERSION` --- The TLS version to use, see [`http.ssl-version`](../configuration/network-and-registries/http-proxy-and-tls.md#httpssl-version).
* `CARGO_HTTP_LOW_SPEED_LIMIT` --- The HTTP low-speed limit, see [`http.low-speed-limit`](../configuration/network-and-registries/http-timeouts-and-requests.md#httplow-speed-limit).
* `CARGO_HTTP_MULTIPLEXING` --- Whether HTTP/2 multiplexing is used, see [`http.multiplexing`](../configuration/network-and-registries/http-timeouts-and-requests.md#httpmultiplexing).
* `CARGO_HTTP_USER_AGENT` --- The HTTP user-agent header, see [`http.user-agent`](../configuration/network-and-registries/http-timeouts-and-requests.md#httpuser-agent).
* `CARGO_INSTALL_ROOT` --- The default directory for [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md), see [`install.root`](../configuration/install-root.md#installroot).
* `CARGO_NET_RETRY` --- Number of times to retry network errors, see [`net.retry`](../configuration/network-and-registries/net.md#netretry).
* `CARGO_NET_GIT_FETCH_WITH_CLI` --- Enables the use of the `git` executable to fetch, see [`net.git-fetch-with-cli`](../configuration/network-and-registries/net.md#netgit-fetch-with-cli).
* `CARGO_NET_OFFLINE` --- Offline mode, see [`net.offline`](../configuration/network-and-registries/net.md#netoffline).
* `CARGO_PROFILE_<name>_BUILD_OVERRIDE_<key>` --- Override build script profile, see [`profile.<name>.build-override`](../configuration/compiler-settings/profile-table-and-overrides.md#profilenamebuild-override).
* `CARGO_PROFILE_<name>_CODEGEN_UNITS` --- Set code generation units, see [`profile.<name>.codegen-units`](../configuration/compiler-settings/profile-setting-keys.md#profilenamecodegen-units).
* `CARGO_PROFILE_<name>_DEBUG` --- What kind of debug info to include, see [`profile.<name>.debug`](../configuration/compiler-settings/profile-setting-keys.md#profilenamedebug).
* `CARGO_PROFILE_<name>_DEBUG_ASSERTIONS` --- Enable/disable debug assertions, see [`profile.<name>.debug-assertions`](../configuration/compiler-settings/profile-setting-keys.md#profilenamedebug-assertions).
* `CARGO_PROFILE_<name>_INCREMENTAL` --- Enable/disable incremental compilation, see [`profile.<name>.incremental`](../configuration/compiler-settings/profile-setting-keys.md#profilenameincremental).
* `CARGO_PROFILE_<name>_LTO` --- Link-time optimization, see [`profile.<name>.lto`](../configuration/compiler-settings/profile-setting-keys.md#profilenamelto).
* `CARGO_PROFILE_<name>_OVERFLOW_CHECKS` --- Enable/disable overflow checks, see [`profile.<name>.overflow-checks`](../configuration/compiler-settings/profile-setting-keys.md#profilenameoverflow-checks).
* `CARGO_PROFILE_<name>_OPT_LEVEL` --- Set the optimization level, see [`profile.<name>.opt-level`](../configuration/compiler-settings/profile-setting-keys.md#profilenameopt-level).
* `CARGO_PROFILE_<name>_PANIC` --- The panic strategy to use, see [`profile.<name>.panic`](../configuration/compiler-settings/profile-setting-keys.md#profilenamepanic).
* `CARGO_PROFILE_<name>_RPATH` --- The rpath linking option, see [`profile.<name>.rpath`](../configuration/compiler-settings/profile-setting-keys.md#profilenamerpath).
* `CARGO_PROFILE_<name>_SPLIT_DEBUGINFO` --- Controls debug file output behavior, see [`profile.<name>.split-debuginfo`](../configuration/compiler-settings/profile-setting-keys.md#profilenamesplit-debuginfo).
* `CARGO_PROFILE_<name>_STRIP` --- Controls stripping of symbols and/or debuginfos, see [`profile.<name>.strip`](../configuration/compiler-settings/profile-setting-keys.md#profilenamestrip).
* `CARGO_REGISTRIES_<name>_CREDENTIAL_PROVIDER` --- Credential provider for a registry, see [`registries.<name>.credential-provider`](../configuration/network-and-registries/registries-table.md#registriesnamecredential-provider).
* `CARGO_REGISTRIES_<name>_INDEX` --- URL of a registry index, see [`registries.<name>.index`](../configuration/network-and-registries/registries-table.md#registriesnameindex).
* `CARGO_REGISTRIES_<name>_MIN_PUBLISH_AGE` --- Minimum publish age for packages from a registry, see [`registries.<name>.min-publish-age`](../configuration/network-and-registries/registries-table.md#registriesnamemin-publish-age).
* `CARGO_REGISTRIES_<name>_TOKEN` --- Authentication token of a registry, see [`registries.<name>.token`](../configuration/network-and-registries/registries-table.md#registriesnametoken).
* `CARGO_REGISTRIES_CRATES_IO_PROTOCOL` --- The protocol used to access [crates.io](https://crates.io/), see [`registries.crates-io.protocol`](../configuration/network-and-registries/registries-table.md#registriescrates-ioprotocol).
* `CARGO_REGISTRY_CREDENTIAL_PROVIDER` --- Credential provider for [crates.io](https://crates.io/), see [`registry.credential-provider`](../configuration/network-and-registries/registry-table.md#registrycredential-provider).
* `CARGO_REGISTRY_DEFAULT` --- Default registry for the `--registry` flag, see [`registry.default`](../configuration/network-and-registries/registry-table.md#registrydefault).
* `CARGO_REGISTRY_GLOBAL_CREDENTIAL_PROVIDERS` --- Credential providers for registries that do not have a specific provider defined. See [`registry.global-credential-providers`](../configuration/network-and-registries/registry-table.md#registryglobal-credential-providers).
* `CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE` --- Default minimum publish age for packages from registries, see [`registry.global-min-publish-age`](../configuration/network-and-registries/registry-table.md#registryglobal-min-publish-age).
* `CARGO_REGISTRY_TOKEN` --- Authentication token for [crates.io](https://crates.io/), see [`registry.token`](../configuration/network-and-registries/registry-table.md#registrytoken).
* `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE` --- How recently published versions are treated during dependency resolution, see [`resolver.incompatible-publish-age`](../configuration/resolver.md#resolverincompatible-publish-age).
* `CARGO_RESOLVER_INCOMPATIBLE_RUST_VERSIONS` --- How incompatible Rust versions are treated during dependency resolution, see [`resolver.incompatible-rust-versions`](../configuration/resolver.md#resolverincompatible-rust-versions).
* `CARGO_RESOLVER_LOCKFILE_PATH` --- The path to the lockfile, see [`resolver.lockfile-path`](../configuration/resolver.md#resolverlockfile-path).
* `CARGO_TARGET_<tuple>_LINKER` --- The linker to use, see [`target.<tuple>.linker`](../configuration/compiler-settings/target-linker-and-runner.md#targettuplelinker). The tuple must be [converted to uppercase and underscores](../configuration/environment-variables.md).
* `CARGO_TARGET_<tuple>_RUNNER` --- The executable runner, see [`target.<tuple>.runner`](../configuration/compiler-settings/target-linker-and-runner.md#targettuplerunner).
* `CARGO_TARGET_<tuple>_RUSTFLAGS` --- Extra `rustc` flags for a target, see [`target.<tuple>.rustflags`](../configuration/compiler-settings/target-rustflags-and-rustdocflags.md#targettuplerustflags).
* `CARGO_TARGET_<tuple>_RUSTDOCFLAGS` --- Extra `rustdoc` flags for a target, see [`target.<tuple>.rustdocflags`](../configuration/compiler-settings/target-rustflags-and-rustdocflags.md#targettuplerustdocflags).
* `CARGO_TERM_QUIET` --- Quiet mode, see [`term.quiet`](../configuration/term.md#termquiet).
* `CARGO_TERM_VERBOSE` --- The default terminal verbosity, see [`term.verbose`](../configuration/term.md#termverbose).
* `CARGO_TERM_COLOR` --- The default color mode, see [`term.color`](../configuration/term.md#termcolor).
* `CARGO_TERM_HYPERLINKS` --- Whether hyperlinks are used in the terminal, see [`term.hyperlinks`](../configuration/term.md#termhyperlinks).
* `CARGO_TERM_UNICODE` --- Whether terminal output can use non-ASCII Unicode characters, see [`term.unicode`](../configuration/term.md#termunicode).
* `CARGO_TERM_PROGRESS_WHEN` --- The default progress bar showing mode, see [`term.progress.when`](../configuration/term.md#termprogresswhen).
* `CARGO_TERM_PROGRESS_WIDTH` --- The default progress bar width, see [`term.progress.width`](../configuration/term.md#termprogresswidth).
* `CARGO_TERM_PROGRESS_TERM_INTEGRATION` --- Whether progress is reported to the terminal emulator, see [`term.progress.term-integration`](../configuration/term.md#termprogressterm-integration).

Source: [`environment-variables`](https://doc.rust-lang.org/1.100.1/cargo/reference/environment-variables.html#configuration-environment-variables).
