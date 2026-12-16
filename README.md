# Week 4 — GitHub Actions CI/CD Starter

A small, original Nginx web app with a GitHub Actions workflow that builds a Docker image and smoke-tests the running container on every push to `main` and every pull request.

## What this project demonstrates

- GitHub Actions workflow written in YAML.
- CI triggers for pushes and pull requests.
- Docker image build using a `Dockerfile`.
- Container startup and HTTP smoke test.
- Workflow logs and failure troubleshooting.
- Safe handling of repository secrets.

> This starter builds and tests the image in GitHub Actions. It does **not** publish the image to Docker Hub, so no Docker Hub credentials or repository secrets are required.

## 1. Run locally (optional)

Open this folder in VS Code and run:

```powershell
docker build -t week4-cicd-web:1.0 .
docker run -d --name week4-cicd-web-test -p 8081:80 week4-cicd-web:1.0
```

Open <http://localhost:8081>. Then test the page:

```powershell
python scripts/smoke_test.py http://127.0.0.1:8081
```

Stop and remove the container:

```powershell
docker rm -f week4-cicd-web-test
```

Or use Docker Compose:

```powershell
docker compose up --build -d
```

Open <http://localhost:8081>, then stop it:

```powershell
docker compose down
```

## 2. Create your GitHub repository

Suggested repository name: `week4-github-actions-cicd`

Create an empty GitHub repository (do not add another README), then open PowerShell in this project folder and run:

```powershell
git init
git add .
git commit -m "Add GitHub Actions Docker CI pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/week4-github-actions-cicd.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git is already initialized in this folder, do not run `git init` again; continue with `git add .` and the remaining appropriate commands.

## 3. Check the GitHub Actions run

1. Open your repository on GitHub.
2. Select the **Actions** tab.
3. Open **Docker CI**.
4. Select the latest run and inspect each step.
5. A successful run shows a green check mark.
6. If a run fails, open the failed step and read the log from the first error.

The workflow file is `.github/workflows/docker-ci.yml`.

## 4. How the pipeline works

1. GitHub starts a temporary Ubuntu runner.
2. It checks out the repository.
3. It builds the Docker image.
4. It starts a container and maps port `8080`.
5. `scripts/smoke_test.py` requests the web page and checks for expected text.
6. It prints the container logs if the smoke test fails and always removes the test container.

## 5. Repository secrets — safety notes

This project does not need secrets for its build-and-test pipeline.

If a future task requires a Docker Hub publishing step:
- Store the Docker Hub username and access token under **Repository → Settings → Secrets and variables → Actions → New repository secret**.
- Use a narrowly scoped access token, not your account password.
- Reference secrets only inside workflow steps with `${{ secrets.SECRET_NAME }}`.
- Never put credentials in source files, YAML literals, screenshots, commit messages, or logs.
- Never print a secret with `echo`.
- Do not create a secret just for this starter project.

If a credential is accidentally committed, deleting the line is not enough: revoke/rotate that credential immediately, then remove it from the repository history as appropriate.

## 6. Useful commands

```powershell
docker images
docker ps -a
docker logs week4-cicd-web-test
docker compose config
```

## 7. Submission checklist

- [ ] GitHub repository contains the project files.
- [ ] `.github/workflows/docker-ci.yml` is present.
- [ ] GitHub Actions run completed successfully.
- [ ] No passwords, tokens, or `.env` files were committed.
- [ ] README explains the pipeline and secret safety.
- [ ] Add your GitHub repository link and LinkedIn post link to your internship submission.
