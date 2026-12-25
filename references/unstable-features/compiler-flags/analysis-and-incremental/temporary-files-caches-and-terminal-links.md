# `-Z` flags for a run of the compiler: `temps-dir`, `cache-proc-macros`, `no-steal-thir` and `terminal-urls`

## `temps-dir`

The `-Ztemps-dir` compiler flag specifies the directory to write the
intermediate files in. If not set, the output directory is used. This option is
useful if you are running more than one instance of `rustc` (e.g. with different
`--crate-type` settings), and you need to make sure they are not overwriting
each other's intermediate files. No files are kept unless `-C save-temps=yes` is
also set.

## `cache-proc-macros`

The tracking issue for this feature is: [#151364](https://github.com/rust-lang/rust/issues/151364)

This option instructs `rustc` to cache (derive) proc-macro invocations using the incremental system. Note that the compiler does not currently check whether the proc-macro is actually "cacheable" or not. If you use this flag when compiling a crate that uses non-pure proc-macros, it can result in stale expansions being compiled.

## `no-steal-thir`

By default, to save on memory, the THIR body (obtained from the `tcx.thir_body` query) is stolen
once no longer used. This is inconvenient for authors of rustc drivers who want to access the THIR.

This option disables the stealing. This has no observable effect on compiler behavior, only on
memory usage.

## `-Z terminal-urls`

The tracking feature for this issue is [#125586](https://github.com/rust-lang/rust/issues/125586)

This flag takes either a boolean or the string "auto".

When enabled, use the OSC 8 hyperlink terminal specification to print hyperlinks in the compiler output.
Use "auto" to try and autodetect whether the terminal emulator supports hyperlinks.
Currently, "auto" only enables hyperlinks if `COLORTERM=truecolor` and `TERM=xterm-256color`.

Source: [`temps-dir`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/temps-dir.html), [`cache-proc-macros`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/cache-proc-macros.html), [`no-steal-thir`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/no-steal-thir.html), [`terminal-urls`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/terminal-urls.html).
