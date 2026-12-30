# A dependency's source with `crate_source.py`

Use this script when the answer is in the code of a dependency: the exact signature of a function, what it does in an edge case, or which feature switches it on. Several versions of a crate often lie side by side in cargo's cache, and a search by folder name can open the wrong one. The script asks cargo which version the project uses and where it is, so registry, Git, path and vendored crates all work.

To see which version of `ureq` a project uses, go to the project's folder and run the script from this skill's folder, the one with `SKILL.md` in it, written here as `<skill>`. `--project` names a project somewhere else.

```sh
python <skill>/scripts/crate_source.py ureq
```

```text
ureq 3.5.2  /home/me/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/ureq-3.5.2
needed by planner 0.1.0
```

## Search or list

| Goal | Command after `crate_source.py` |
| --- | --- |
| Search the crate's text with a regular expression | `ureq "fn timeout"` |
| List its public functions, types, traits, constants and macros | `ureq --items` |
| Only the items whose line matches | `ureq --items "Agent"` |
| Only some files | `ureq --items --file "src/config*"` |
| Private items too, for a crate of your own workspace | `planner --items --private` |
| Ignore upper and lower case, or print more lines | `ureq "timeout" -i --limit 200` |

Each item stands on one line with its place and the `impl` or `trait` that holds it, even when the source spreads it over several lines:

```text
src/agent.rs:123: pub fn config_builder() -> ConfigBuilder<AgentScope>   [impl Agent]
src/config.rs:247: pub fn new_agent(&self) -> Agent   [impl Config]
```

The search covers `.rs`, `.toml` and `.md` files. Open the file at the line it names for the whole code. Links that lead out of the crate's folder are not followed; the script names them.

The list of public items is read from the text:

- The functions, types and constants of a public trait are in it. Those of an `impl` for a trait are not; look at the trait.
- A `macro_rules!` macro is in it when it has `#[macro_export]`.
- Items that a macro makes and names passed on with `pub use` are missing.
- A public item in a private module is in it, although other crates cannot reach it there.

## Several versions in one project

A name can be written with `-` or `_`. When a project uses two crates whose names differ only in that, the exact name counts.

When a project uses several versions of a crate, the script opens the one that the workspace itself asks for and names the others. When that is not clear it stops and lists them with the crates that need each one. Then name the version:

```sh
python <skill>/scripts/crate_source.py windows-sys@0.61.2 --items --file "*Threading*"
```

## Status and limits

The exit status is 0 when something was found, 1 when nothing matched, and 2 when the crate cannot be named or read. The script never downloads anything and never writes `Cargo.lock`. When a crate is not on the computer yet, or the project has no `Cargo.lock`, it says so; `cargo fetch` in the project gets both.

Use it only on a project that you would build. Cargo reads the project's configuration to answer, and that can name a program that cargo then starts, such as a [`rustc-wrapper`](../cargo/cargo-reference/configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md).

For the standard library, use the [`std`](../std/INDEX.md), [`core`](../core/INDEX.md) and [`alloc`](../alloc/INDEX.md) pages of this skill.
