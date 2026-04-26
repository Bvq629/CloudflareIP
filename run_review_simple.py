#!/usr/bin/env python3
"""Simple Human Review check for Issue #20."""

import os
import sys

def review_changes():
    """Quick review of the implemented changes."""
    
    workspace = "/home/kees/.hermes/skills/github-profile-builder-ai/workspaces/gslege-CloudflareIP-issue-20"
    
    print("🧑‍💻 HUMAN REVIEW: Issue #20 Changes")
    print("=" * 60)
    
    # 1. Check requirements.txt
    req_path = os.path.join(workspace, "requirements.txt")
    if os.path.exists(req_path):
        with open(req_path, 'r') as f:
            content = f.read()
            
        issues = []
        
        if "bs4" in content:
            issues.append("❌ ERROR: bs4 should be removed!")
        else:
            print("✅ bs4 duplicate successfully removed")
        
        if "beautifulsoup4" not in content:
            issues.append("❌ ERROR: beautifulsoup4 missing!")
        else:
            print("✅ beautifulsoup4 present")
        
        if "bs4" not in content and "beautifulsoup4" in content:
            print("✅ requirements.txt - PASSED")
        else:
            print("❌ requirements.txt - FAILED")
            return False
    else:
        print("❌ requirements.txt not found!")
        return False
    
    # 2. Check workflow file
    wf_path = os.path.join(workspace, ".github/workflows/ci.yml")
    if os.path.exists(wf_path):
        with open(wf_path, 'r') as f:
            wf_content = f.read()
        
        issues = []
        
        if "strategy:" in wf_content and "matrix:" in wf_content:
            print("✅ Matrix strategy implemented")
        else:
            issues.append("❌ ERROR: No matrix strategy!")
        
        if "actions/checkout@v4" in wf_content:
            print("✅ Using checkout v4")
        elif "actions/checkout@v3" in wf_content:
            print("⚠️  Using checkout v3 (could upgrade to v4)")
        else:
            print("❌ Unknown checkout action")
        
        if "fail-fast: false" in wf_content:
            print("✅ fail-fast disabled")
        else:
            print("⚠️  fail-fast not explicitly disabled")
        
        if "continue-on-error: true" in wf_content:
            print("✅ continue-on-error enabled")
        else:
            print("⚠️  continue-on-error not explicitly set")
        
        if len(issues) == 0:
            print("✅ GitHub workflow - PASSED")
        else:
            print("❌ GitHub workflow - FAILED")
            print("\n".join(issues))
            return False
    else:
        print("❌ ci.yml not found!")
        return False
    
    # 3. Check old workflow files
    workflows_dir = os.path.join(workspace, ".github/workflows")
    old_files = []
    if os.path.exists(workflows_dir):
        for f in os.listdir(workflows_dir):
            if f.endswith(".yml") and f not in ["ci.yml"]:
                old_files.append(f)
    
    print(f"ℹ️  {len(old_files)} old workflow files to delete")
    print(f"   Files: {', '.join(old_files[:5])}{'...' if len(old_files) > 5 else ''}")
    
    print("\n" + "=" * 60)
    if len(old_files) == 12:
        print("✅ All old workflows present (ready to delete)")
    elif len(old_files) == 0:
        print("✅ Old workflows already cleaned up")
    else:
        print(f"⚠️  Unexpected number of workflow files: {len(old_files)}")
    
    print("\n🎉 OVERALL VERDICT: CHANGES LOOK GOOD!")
    print("\nNext steps:")
    print("1. Manually review `requirements.txt` changes")
    print("2. Manually review `ci.yml` workflow")
    print("3. Consider upgrading action versions (optional)")
    print("4. Delete old workflow files")
    print("5. Commit and push")
    
    return True

if __name__ == "__main__":
    success = review_changes()
    sys.exit(0 if success else 1)
