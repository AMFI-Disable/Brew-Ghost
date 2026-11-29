# Changelog

All notable changes, features, and release history for Brew-Ghost are documented in this file.

---

## [Unreleased]

### Fixed

- Scans distinguish command, history-file and installation dates, retain the latest evidence across merged shell sessions, and exclude packages whose idle time cannot be estimated. Zsh entries with a zero timestamp use the history file date.

- The CLI now accepts the JSON flag on either side of the days threshold, validates trailing options before saving, and reports failed settings writes.

- The website now documents the default scan command, the Zsh history source and the whole-list removal confirmation.

### Changed

- Added Simplified Chinese usage and contribution guides and bilingual reporting and review templates.

- Restored the Star History chart section and links in `readme.md` and `website/src/main.ts`.
- Aligned documentation markdown header casing with Title Case guidelines.

---

## [1.1.1] - Official Branding & Identity Standardization

### Changed

- **Official Nomenclature**: Standardized all project documentation, help output, and references to the official name `Brew-Ghost` instead of all lowercase.
- **Dual CLI Aliasing**: Supported binary execution under both `Brew-Ghost` and `brew-ghost` in Homebrew distribution formulas.

---

## [1.1.0] - Behavioral Engine Enhancements

### Added

- **Structured JSON Reporting**: Added support for structured output formats to enable scripting and piping into automated maintenance workflows.
- **Enhanced Cellar Metadata Parsing**: Improved directory footprint calculations across multi-versioned Cellar installations.

### Fixed

- **Memory String Formatting**: Cleaned up internal memory representations and unit formatting for gigabyte-scale package installations.
- **Safety Fallback Verification**: Hardened recent installation date checks to prevent false positive ghost detections for newly added packages.

---

## [1.0.0] - Initial Production Release

`Brew-Ghost` is a behavioral cleanup tool that identifies and purges unused Homebrew packages by analyzing terminal shell history.

### Added

#### Behavioral Shell Analysis

- **Shell History Cross-Referencing**: Analyzes `~/.zsh_history` to track the last executed timestamp of each top-level package.
- **Leaves Isolation**: Automatically gathers top-level packages using `brew leaves`, preserving dependency chains.

#### Safety Safeguards

- **Install Date Fallback**: Uses the original package installation timestamp if the command does not appear in shell history, protecting newly installed formulas.
- **Grace Period Protection**: Safeguards packages without extended history metadata by defaulting to file modification time.
- **Interactive Confirmation**: Prompts users for explicit approval (`[y/N]`) before any removals occur in `--exorcise` mode.

#### Reporting And Inspection

- **Terminal ASCII Reporting**: Clean formatted tables displaying package name, disk footprint, and idle duration.
- **Dry-Run Inspection**: Safe, default read-only scanning mode.
