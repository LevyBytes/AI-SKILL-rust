# Dependency resolution

- Open when an overview of the algorithm is needed, with pseudo-code for how candidates are ordered and rejected. [Dependency resolution: constraints and heuristics of the resolver](how-the-resolver-chooses.md).
- Open when `cargo tree` or `cargo update` shows a surprise: an unexpected crate, feature, duplicate or old version, or a release that broke the build. [Troubleshooting dependency resolution](troubleshooting/INDEX.md).
- Open when `bitflags = "*"` or `"1.0"` should be traced to the version written to the lock file. [Version numbers and version requirements: the highest version that matches](version-numbers-and-requirements.md).
- Open when types of the same name do not match because two incompatible versions are in the graph. [SemVer compatibility: when two requirements share one copy of a crate](semver-compatibility.md).
- Open when asking which commands keep `Cargo.lock` as it is, which ones change it, and what `cargo update` and `--locked` do. [Lock file priority and dependency updates](lock-file-and-updates.md).
- Open when an older release of a dependency is chosen because the newest one needs a newer toolchain than yours. [Rust version in resolution: `resolver.incompatible-rust-versions`](rust-version.md).
- Open when a release exists but is ignored because it is too new for `min-publish-age` or was withdrawn. [Versions the resolver skips: publish age and yanked versions](publish-age-and-yanked-versions.md).
- Open when the lock file holds crates that no enabled feature needs, or when features differ per target and build kind. [Features in resolution, with resolver versions 1 and 2](features.md).
- Open when resolution fails because two versions of a `-sys` crate link the same library. [`links`: one copy of a native library per binary](links.md).
- Open when two packages depend on each other through `[dev-dependencies]`, or when platform and build dependencies enter the graph. [Dependency kinds and dev-dependency cycles](dependency-kinds-and-cycles.md).
- Open when choosing `"1"`, `"2"` or `"3"`, or asking which one an edition or a virtual workspace gets. [Resolver versions: the `resolver` field](resolver-versions.md).
- Open when a library should declare its dependencies so that other packages can still resolve. [Recommendations for versions and dependency requirements](recommendations.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
