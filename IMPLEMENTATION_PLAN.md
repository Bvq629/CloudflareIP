# Issue #20 Implementation Plan

Based on automated review feedback, implementing:

## 1. Fix requirements.txt
- Remove duplicate `bs4` (shim for beautifulsoup4)
- Pin versions for reproducibility

## 2. Consolidate 13 identical workflow files
- Create single matrix-based workflow
- Delete old individual files
- Update GitHub Actions versions
- Add security hardening

## Files to Modify:
- requirements.txt
- .github/workflows/regions.yml (NEW - consolidated)
- .github/workflows/*.yml (13 files to DELETE)
