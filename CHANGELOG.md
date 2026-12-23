# Changelog

All notable changes to `simaptic-pack-python-privesc` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.1]

### Fixed

- `unix_privesc_check` had `awk '{print)$5)}'` instead of `awk '{print($5)}'`, causing a syntax error when enumerating mounted filesystems.

## [1.0.0]

### Added

- Initial release: the `python-privesc` modules, split from Empire core.
