# Keep Rust build folders small

Clearing build output helps for a while. These habits and settings slow down how fast it comes back. Each has a price, so choose what fits the project. Settings in `Cargo.toml` or `.cargo/config.toml` concern everyone who works on the project: change them only when its owner agrees.

## Why build folders grow

| Cause | What happens |
| --- | --- |
| Variants | Cargo keeps a separate copy for each combination of features, compiler version, profile and `RUSTFLAGS`. Going back to an earlier combination is then fast. The copies of combinations you never use again stay. |
| Updates | After `cargo update` the old versions of the dependencies stay beside the new ones. |
| Debug information | The `dev` profile writes full debug information for every dependency, also for those you never step into. |
| Incremental caches | The compiler saves its work on your own packages to be faster next time. Every variant has its own cache. |
| One folder for each task | Every checkout, review or agent session that builds in a folder of its own compiles and keeps all dependencies once more. |

Cargo itself [does not clean build folders](../cargo/cargo-reference/configuration/cache-auto-clean.md#global-caches).

## Write less debug information

```toml
[profile.dev]
debug = "line-tables-only"

[profile.dev.package."*"]
debug = false
```

Panic messages and backtraces still show files and lines of your own code. Builds get faster and smaller. A debugger, however, no longer shows variables, and to get that back you have to build everything again. The Cargo Book recommends this setting and adds [a separate profile for debugging](../cargo/cargo-guide/build-performance/less-debug-information.md).

## Switch incremental compilation off for builds you make once

```sh
CARGO_INCREMENTAL=0 cargo test
```

In PowerShell:

```powershell
$env:CARGO_INCREMENTAL = "0"; cargo test
```

The caches only help when you build the same packages again after a change. For CI, for checking a pull request once, or for a build whose result you keep, they are waste. The `release` profile does not write them anyway. While you develop, leave them on. See [`incremental`](../cargo/cargo-reference/profiles/incremental.md).

## Never share a build folder between checkouts of one project

It looks like an easy way to save space: point `CARGO_TARGET_DIR` of several worktrees or clones of a project to one folder. **Do not do that.** Cargo takes the packages of both checkouts for the same ones and decides by file times whether to compile. When the second checkout's files are older than the first one's build, Cargo compiles nothing, reports success, and gives you the program of the first checkout:

```text
checkout A: cargo run   compiled          prints A
checkout B: cargo run   did not compile   prints A
```

This was tried with Cargo 1.95 and 1.101. Tests then pass or fail for the wrong code.

Different projects can share a folder. Each package still gets its own files, and dependencies with the same version, features and settings are compiled once. Two things to know: builds in one folder wait for each other, and two programs with the same name overwrite each other's finished file.

## Give each task's build folder an end

A checkout for one task needs a build folder of its own, for the reason above. So plan its end when you make it:

- Leave the build folder inside the checkout. When the checkout goes, the build goes with it.
- When `CARGO_TARGET_DIR` has to point elsewhere, use a place where you will look again, not a new name in a temporary folder for each run.
- When the task is done, delete its `debug` folder.

## A routine

Once a month, or when the disk gets full:

1. List everything, with the parts you can do without: `clean_builds.py list ~/projects --part debug --save builds.txt`.
2. Look through the list. What was written to in the last 24 hours is left out already.
3. Delete: `clean_builds.py delete --from builds.txt`.
4. For the projects you are working on now, delete only the caches: `clean_builds.py list ~/projects/kaizen_planner --part incremental`.

[Find old build output](old-build-output.md) explains these commands.
