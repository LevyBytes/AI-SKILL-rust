# `[source]`: keys for replacing a package source

The `[source]` table defines the registry sources available. See [Source
Replacement](../../specifying-dependencies/source-replacement/when-to-replace-a-source.md) for more information. It consists of a sub-table for each named
source. A source should only define one kind (directory, registry,
local-registry, or git).

## `source.<name>.replace-with`

* Type: string
* Default: none
* Environment: not supported

If set, replace this source with the given named source or named registry.

## `source.<name>.directory`

* Type: string (path)
* Default: none
* Environment: not supported

Sets the path to a directory to use as a directory source.

## `source.<name>.registry`

* Type: string (url)
* Default: none
* Environment: not supported

Sets the URL to use for a registry source.

## `source.<name>.local-registry`

* Type: string (path)
* Default: none
* Environment: not supported

Sets the path to a directory to use as a local registry source.

## `source.<name>.git`

* Type: string (url)
* Default: none
* Environment: not supported

Sets the URL to use for a git repository source.

## `source.<name>.branch`

* Type: string
* Default: none
* Environment: not supported

Sets the branch name to use for a git repository.

If none of `branch`, `tag`, or `rev` is set, defaults to the `master` branch.

## `source.<name>.tag`

* Type: string
* Default: none
* Environment: not supported

Sets the tag name to use for a git repository.

If none of `branch`, `tag`, or `rev` is set, defaults to the `master` branch.

## `source.<name>.rev`

* Type: string
* Default: none
* Environment: not supported

Sets the [revision](https://git-scm.com/docs/gitrevisions) to use for a git repository.

If none of `branch`, `tag`, or `rev` is set, defaults to the `master` branch.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#source).
