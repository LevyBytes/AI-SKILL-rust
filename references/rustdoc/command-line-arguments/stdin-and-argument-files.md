# `-` and `@path`: reading source from stdin and flags from a file

## `-`: load source code from the standard input

If you specify `-` as the INPUT on the command line, then `rustdoc` will read the
source code from stdin (standard input stream) until the EOF, instead of the file
system with an otherwise specified path.

## `@path`: load command-line flags from a path

If you specify `@path` on the command-line, then it will open `path` and read
command line options from it. These options are one per line; a blank line indicates
an empty option. The file can use Unix or Windows style line endings, and must be
encoded as UTF-8.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustdoc/command-line-arguments.html#--load-source-code-from-the-standard-input).
