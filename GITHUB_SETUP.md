# 🚀 GitHub Setup Guide

## Quick Setup (5 Minutes)

### Step 1: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `universal-triage-protocol`
3. Description: `Emergency medical triage system with survival optimization`
4. Make it **Public** (for hackathon visibility)
5. **DO NOT** check "Add a README file" (we already have one)
6. Click "Create repository"

### Step 2: Push Your Code

After creating the repository, GitHub will show you commands. Use these instead:

```bash
# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/universal-triage-protocol.git

# Rename branch to main
git branch -M main

# Push your code
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### Step 3: Verify

Go to your repository URL:
`https://github.com/YOUR_USERNAME/universal-triage-protocol`

You should see all 23 files!

## Alternative: Use GitHub CLI (Faster)

If you have GitHub CLI installed:

```bash
gh repo create universal-triage-protocol --public --source=. --remote=origin --push
```

## What Gets Pushed

✅ All 23 files including:
- Complete working application
- Dark medical theme UI
- All documentation
- Test suite
- Setup scripts

## Repository Settings (Optional)

After pushing, you can:

1. **Add Topics**: Go to repository → About → Add topics
   - Suggested: `medical`, `triage`, `healthcare`, `streamlit`, `python`, `hackathon`

2. **Add Description**: 
   - "AI-powered medical triage system with survival optimization and Fortress mode fallback"

3. **Enable GitHub Pages** (for documentation):
   - Settings → Pages → Deploy from branch → main → /docs

## Troubleshooting

**Error: "remote origin already exists"**
```bash
git remote remove origin
git remote add origin YOUR_REPO_URL
```

**Error: "failed to push"**
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

**Authentication Issues**
- Use Personal Access Token instead of password
- Generate at: https://github.com/settings/tokens

## Need Help?

The code is already committed locally. You just need to:
1. Create the GitHub repository (2 minutes)
2. Run 3 commands (1 minute)

Total time: ~3 minutes!
