# Changelog

This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.7.0]

### Added

- **Tools**:
  - `getSnapshotScores()` and `getSnapshotScoresBreakdown()` - When the connected DX API returns them, each driver has `related_workflows` and each workflow has `related_drivers`, the `id` and `name` of the related items the snapshot asked. The descriptions say how to follow an `id` to the other score type
  - `compareSnapshotScores()` - Driver results include `related_workflows` and workflow results include `related_drivers` from the current snapshot when the connected DX API returns them. An empty list means nothing is related, and a missing field means the API predates the feature
- **Skills**:
  - `snapshot-summary` - Explains a driver drop with the workflows in the driver's `related_workflows`, when the field is present, before falling back to a workflow or tool that measures the same friction

## [1.6.0]

### Added

- **Tools**:
  - `listAttributeGroups()` - List attribute groups and their attribute values. The IDs feed the `attribute_ids` filter in `getSnapshotScores()`, `getSnapshotScoresBreakdown()`, and `compareSnapshotScores()` and `attribute_group_id` in `getSnapshotScoresBreakdown()`

## [1.5.0]

### Added

- **Tools**:
  - `getSnapshotComments()` - Driver comments for a snapshot, newest first, with commenter identities removed
  - `compareSnapshotScores()` - DXI, driver, workflow, impact, CSAT, or allocation scores for a snapshot with the change from an optional comparison snapshot, matched by id, plus direction and, where there is a benchmark, distance from p75
- **Skills**:
  - `snapshot-summary` - Summarizes the latest completed snapshot against the previous one. Served as `skill://snapshot-summary/SKILL.md`. Uses `compareSnapshotScores()` for the arithmetic
- **Prompts**:
  - `summarizeSnapshot` - Runs the `snapshot-summary` skill, with an optional `team` argument

### Changed

- Requires `fastmcp>=4.1.1` (was `>=2.14.3`) for the skills provider that serves `skill://` resources

## [1.4.0]

### Added

- **Tools**:
  - `listSnapshots()` - List completed snapshots with participation counts
  - `listSnapshotBranches()` - List snapshot branches
  - `listSnapshotTeams()` - List the teams captured in a snapshot with manager and hierarchy fields
  - `getSnapshotScores()` - Aggregate driver, workflow, impact, CSAT, DXI, or allocation scores for a snapshot, filterable by teams, snapshot teams, groups, attributes, and branches
  - `getSnapshotScoresBreakdown()` - Break a single score down by snapshot team, group, branch, or attribute value

## [1.3.0]

### Changed

- **Performance Improvements**:
  - Updated default pagination limits from 50 to 20 for `listEntities()`, `listInitiatives()`, `getInitiativeDetails()`, and `listScorecards()` for better performance/reduced payload size
  - Added `search_term` parameter to `listEntities()` tool to enable efficient entity search and discovery
  - Updated `reviewTasks` prompt to encourage use of the new search functionality

## [1.2.0]

### Added

- **Tools**:
  - `listTeams()` - List all teams in DX
  - `getTeamDetails()` - Retrieve details for an individual team by team_id, reference_id, or team_emails
  - `listInitiatives()` - List all initiatives with summary information and filtering options
  - `getInitiativeDetails()` - Get comprehensive initiative details including info and progress report
  - `listScorecards()` - List all active scorecards with pagination
  - `getScorecardInfo()` - Retrieve detailed scorecard information including levels and checks
  - `reviewTasks()` - Tool for reviewing and resolving outstanding DX tasks/failing checks

- **Prompts**:
  - `reviewTasks` - Comprehensive workflow prompt for identifying, analyzing, and resolving failing DX scorecard checks with EXECUTE/PLAN/BLOCKED decision framework

## [1.1.0]

### Added

- **Tools**:
  - `listEntities()` - Browse the DX software catalog with pagination and filtering
  - `getEntityDetails()` - Get comprehensive entity information including tasks and scorecards

### Environment Variables

- Catalog related tools require `WEB_API_TOKEN` environment variable

## [1.0.0] - Initial Release

### Added

- Initial release with `queryData()` tool for SQL queries against DX Data Cloud

### Environment Variables

- Requires `DB_URL` environment variable for database connections
