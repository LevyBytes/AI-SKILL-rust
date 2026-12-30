# Find old build output with `clean_builds.py`

Rust builds fill disks. Cargo keeps a compiled copy of every dependency for each combination of features, compiler version and settings, together with debug information and incremental caches, and it never removes any of it. Its automatic cleaning covers only the downloads in its home folder: for build output it is [not implemented yet](../cargo/cargo-reference/configuration/cache-auto-clean.md#global-caches). A project worked on for a few weeks can hold 100 GB, so clearing build output is upkeep that comes back.

This script lists every build folder it finds, says what each part of it is and how much space it takes, and deletes the parts you choose. Listing never changes anything. Deleting is a command of its own, and it takes only parts that you name.

Everything it deletes can be built again. The price is time: the next build compiles what is missing.

## See what a project has built

Start the script in the project's folder. `<skill>` stands for the folder that holds this skill's `SKILL.md`:

```sh
python <skill>/scripts/clean_builds.py
```

```text
/home/me/kaizen_planner/target
  * debug                                   31.4 GB    14,625 files  2 days ago
      stays, not made by Cargo: notes.db (4.0 MB)
      incremental                           14.0 GB     1,902 files  2 days ago
    release                                  6.1 GB       840 files  12 days ago  programs: planner, planner-cli
    doc                                    402.0 MB     2,310 files  30 days ago

1 build folder in /home/me/kaizen_planner: 37.9 GB
* chosen by --part debug: 1 folder, 31.4 GB would come back
Nothing was deleted.

To delete them, run this in a terminal yourself:
python3 /home/me/skills/rust/scripts/clean_builds.py delete /home/me/kaizen_planner/target/debug
```

- A `*` marks the parts that are chosen. A `!` marks one that is chosen but cannot go now, and the line below it says why.
- The size is the space that comes back. Cargo gives many files two names, and each file counts once. 1 GB is 1024 × 1024 × 1024 bytes, as Windows shows it.
- The time is the last write in that part.
- `programs` are the finished programs in it. Look at them before you delete `release`: it may be the only copy.
- `stays` and `not made by Cargo` name what the script leaves alone; see [what stays](build-output-parts.md#what-stays).

When the folder holds a `Cargo.toml`, the script also asks cargo where the project builds, so it finds a build folder that a configuration file or `CARGO_TARGET_DIR` puts elsewhere.

## Search whole folders

```sh
python <skill>/scripts/clean_builds.py list ~/projects ~/experiments --exclude ~/projects/kaizen_planner
```

This finds every build folder below the given ones, whatever its name is, also those that an old setting or a finished task left behind. The largest comes first. With hundreds of thousands of files this can take a minute, and the bottom line shows how far it is. Links are not followed, and `.git` and `node_modules` are not searched. `--exclude` leaves out a folder with everything below it, and can be given several times.

Builds that [`rust_check.py --wsl`](check-rounds.md) made on Linux lie in WSL. List them there: `python3 <skill>/scripts/clean_builds.py list ~/.cache/rust-scripts`.

## Choose the parts

`--part` takes names with commas between them, or is given several times. Without it the choice is `debug`.

| Goal | Option |
| --- | --- |
| Development builds, usually most of the space | none, or `--part debug` |
| Release builds | `--part release` |
| Both | `--part debug,release` |
| A profile of your own | `--part ci` |
| Only the caches, for a project you are working on now | `--part incremental` |
| Documentation that `cargo doc` made | `--part doc` |
| Everything but `tmp` | `--part all` |

`dev` and `test` mean `debug`, and `bench` means `release`, because Cargo keeps those profiles there. A name covers every target triple: `release` also chooses `wasm32-unknown-unknown/release`. The [table of parts](build-output-parts.md#the-parts) describes each one and what it costs to delete it.

`--part incremental` is the gentle choice. The compiled dependencies stay, and nothing is compiled again until you change a file. Then your own changed packages are compiled in full once, which fills their caches again.

## Save the choice as a list

With many folders, write the choice to a file, look through it, and delete from it:

```sh
python <skill>/scripts/clean_builds.py list ~/projects --part debug,release --save builds.txt
```

```text
# 31.4 GB, last written 5 days ago
/home/me/projects/kaizen_planner/target/debug

# 6.1 GB, last written 2 hours ago, with finished programs: importer. Left out, because it may still be in use; take the # away to delete it
# /home/me/projects/importer/target/release
```

- To keep a folder, remove its line or put `#` in front of it.
- A part written to in the last 24 hours starts with `#`, because someone may still be working with it. A part that is in use does too, with the reason. An `incremental` folder is judged by itself: old caches are offered even when the rest of the profile is new.
- `--save` never writes over a file that is there, so your changes to a list are safe.

Then [delete what the list names](build-output-deletion.md). To need this less often, see [keep build folders small](small-build-folders.md).
