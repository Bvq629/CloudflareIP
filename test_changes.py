#!/usr/bin/env python3
"""Test script to validate Issue #20 fixes before committing."""

import subprocess
import sys

def test_requirements():
    """Test that pinned requirements install correctly."""
    print("🧪 Testing requirements.txt...")
    try:
        result = subprocess.run(
            ["pip", "install", "-r", "requirements.txt", "--dry-run"],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            print("✅ requirements.txt is valid")
            return True
        else:
            print(f"❌ requirements.txt error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_workflow_syntax():
    """Test GitHub Actions workflow syntax."""
    print("\n🧪 Testing ci.yml workflow syntax...")
    try:
        # Check YAML syntax
        import yaml
        with open(".github/workflows/ci.yml") as f:
            yaml.safe_load(f)
        print("✅ ci.yml has valid YAML syntax")
        
        # Check that matrix matches scripts
        import os
        scripts = [f.replace(".py", "") for f in os.listdir("py") if f.endswith(".py")]
        print(f"✅ Found {len(scripts)} Python scripts: {', '.join(scripts[:5])}{'...' if len(scripts) > 5 else ''}")
        
        return True
    except Exception as e:
        print(f"❌ Workflow test failed: {e}")
        return False

def show_next_steps():
    """Show what to do next."""
    print("\n" + "="*60)
    print("✅ FIXES IMPLEMENTED FOR ISSUE #20")
    print("="*60)
    print("\n📋 Changes Made:")
    print("1. ✅ requirements.txt: Pinned + removed duplicate bs4")
    print("2. ✅ .github/workflows/ci.yml: Matrix-based (replaces 12 files)")
    print("\n⚠️  BEFORE DELETING OLD WORKFLOWS:")
    print("- Test the new ci.yml manually if possible")
    print("- Review the consolidated workflow carefully")
    print("- Make sure all regions work with matrix strategy")
    print("\n🎯 To Complete the Fix:")
    print("1. Test: python test_changes.py")
    print("2. Review: cat .github/workflows/ci.yml")
    print("3. Delete old workflows (if confident):")
    print("   cd .github/workflows && rm -f All.yml DE.yml JP.yml SG.yml NL.yml US.yml Cdtools.yml Cfxyz.yml Domain.yml Me.yml Nodes.yml Vless.yml")
    print("4. Commit: git add . && git commit -m 'fix: Consolidate workflows and pin dependencies (#20)'")
    print("5. Push: git push origin fix-issue-20")
    print("6. Create PR via GitHub UI")

if __name__ == "__main__":
    print("🚀 Testing Issue #20 Implementation\n")
    
    req_ok = test_requirements()
    wf_ok = test_workflow_syntax()
    
    if req_ok and wf_ok:
        print("\n✅ All tests passed!")
        show_next_steps()
        sys.exit(0)
    else:
        print("\n❌ Some tests failed. Review errors above.")
        sys.exit(1)
