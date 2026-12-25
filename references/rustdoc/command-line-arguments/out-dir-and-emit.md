# `--out-dir` and `--emit`: where output goes and what is written

## `-o`/`--out-dir`: output directory path

Using this flag looks like this:

```bash
$ rustdoc src/lib.rs -o target/doc
$ rustdoc src/lib.rs --out-dir target/doc
```

By default, `rustdoc`'s output appears in a directory named `doc` in
the current working directory. With this flag, it will place all output
into the directory you specify.

## `--emit`: control the types of output for rustdoc to emit

This flag controls the types of output by rustdoc. It accepts a comma-separated
list of values, and may be specified multiple times. The valid emit kinds are:

- `html-static-files` --- Generates shared static files whose contents are
  tied to a specific toolchain version. These are written with a filename
  that includes a hash of their contents, so they are safe to cache with
  the change if the toolchain version or their contents change, or with the
  `Cache-Control: immutable` directive.
- `html-non-static-files` --- Generates files based on the crate(s) being
  documented. These file names need to be deterministic so there is no
  content-hash in their file names.
- `dep-info` --- Generates a file with Makefile syntax that indicates all the
  source files that were loaded to document the crate. The default output
  filename is `CRATE_NAME.d`. This emit type can can optionally be followed by
  `=` to specify an explicit output path, for example,
  `--emit=dep-info=/path/to/foo.d`. The output can be sent to stdout by
  specifying `-` as the path (e.g., `--emit=dep-info=-`).

Using this flag looks like this:

```bash
$ rustdoc src/lib.rs --emit=html-static-files,html-non-static-files,dep-info=/path/to/build/cache/foo.d
```

If not specified, the default emit types would be
`--emit=html-static-files,html-non-static-files`.

Output files are written to the current directory unless the `--out-dir` flag is used.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustdoc/command-line-arguments.html#-o--out-dir-output-directory-path).
