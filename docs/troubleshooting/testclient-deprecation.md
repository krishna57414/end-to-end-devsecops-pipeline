
# TestClient Dependency Deprecation

## Incident Reference

DEVSEC-004

## Problem

During automated API testing, Pytest reported a
StarletteDeprecationWarning indicating that the
httpx integration with TestClient was deprecated.

## Impact

Application tests continued to pass, but the
deprecated integration introduced a potential
future compatibility risk.

## Root Cause

The installed Starlette version preferred httpx2
over the existing httpx testing dependency.

## Resolution

1. Installed httpx2 while constraining application
   dependency versions.
2. Removed the deprecated httpx dependency.
3. Regenerated requirements-dev.txt.
4. Executed dependency compatibility checks.
5. Reran the automated test suite.

## Validation Results

- Dependency compatibility check passed.
- All 11 automated tests passed.
- No warnings were reported.
- Statement coverage reached 100%.
- Test execution returned exit code 0.

## Preventive Actions

- Monitor dependency deprecation warnings.
- Review dependency changes before upgrading.
- Maintain pinned dependency versions.
- Separate development and production dependencies.
- Execute regression tests following dependency changes.

## Lessons Learned

Successful test execution does not necessarily
indicate that all dependencies are future-proof.

Deprecation warnings should be investigated and
resolved through controlled dependency changes
and regression testing.
