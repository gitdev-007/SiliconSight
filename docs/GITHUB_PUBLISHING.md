# Publish this project to GitHub

## 1. Create the GitHub repository

1. Sign in at https://github.com/.
2. Select **New repository**.
3. Repository name: `racksight-ai`.
4. Short description: `Research prototype for AI-assisted visual data-centre rack inspection`.
5. Choose Public only if you are comfortable publishing the code and synthetic sample images. Keep customer data private.
6. Do not initialise with another README because this package already contains one.

## 2. Upload from Windows PowerShell

Extract the ZIP, open PowerShell in the extracted `racksight_project` folder, then run:

```powershell
git init
git add .
git commit -m "Initial RACKSIGHT WiDS research project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/racksight-ai.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username. GitHub may ask you to authenticate in a browser.

## 3. Test before publishing

```powershell
pip install -r requirements-dev.txt
pip install -e .
pytest
streamlit run app.py
```

## 4. Link to paste in the WiDS resources field

After you create and push the repository, paste your actual URL:

`https://github.com/YOUR-USERNAME/racksight-ai`

Do not paste the placeholder URL above. The WiDS form asks for a GitHub, Drive or Notion URL; the ZIP file path is not a substitute for a public resource URL.

## 5. Week 1 resources checklist

Before the mentor registration/resource deadline, ensure the repository contains:
- README and installation steps.
- Project overview and four-week plan.
- Required resource links.
- Synthetic demo images.
- Baseline source code and tests.
- Data-collection and safety policy.
