<<<<<<< HEAD
# AI-Powered Intelligent Pack Design
12
Production-oriented FastAPI + vanilla JS app that enforces a strict packaging-engineering workflow from concept to approved STEP CAD.

## Features
- Strict 7-step state-machine workflow (never jumps ahead).
- Backend-only integration with Straive LLM Foundry endpoints.
- Chat + image generation/edit APIs.
- LLM-generated CadQuery script + STEP export with server-side cache and in-app STEP viewer.
- Provider toggle for STEP CAD (`Gemini` / `GPT`) in the Approve & 3D UI.
- Asset baseline search from local `assets/` images using AI-generated metadata.
- Session persistence in SQLite.
- Request validation, rate limiting, redacted logging, CORS.
- ChatGPT-style UI with design preview, version history, workflow indicator.
- 3-screen production flow:
  - Requirements + Baseline
  - Edit Studio (recommended edits + manual edits)
  - Approval + 3D status + viewer

## Tech
- Backend: FastAPI
- Frontend: HTML/CSS/JS
- AI Gateway: Straive LLM Foundry
- CAD kernel scripting: CadQuery (LLM-generated script executed server-side to export STEP)

## Environment Variables
Set these before running:

- `STRAIVE_API_KEY` (required for real Straive calls)
- `STRAIVE_MODEL` (optional, default `gpt-4o-mini`)
- `CORS_ORIGINS` (optional, comma-separated, default `*`)
- `APP_DB_PATH` (optional, default `app.db`)
- `ASSETS_DIR` (optional, default `assets`)
- `AUTO_INDEX_ASSETS` (optional, default `false`; if true, auto-indexes asset images during Step 3 baseline decision)
- `CACHE_DIR` (optional, default `tmp_runtime/cache`)
- `SESSION_IMAGES_DIR` (optional, default `tmp_runtime/session_images`)
- `CAD_CODEGEN_URL` (optional, default `https://llmfoundry.straivedemo.com/vertexai/google/models/gemini-2.5-pro:generateContent`)
- `LOG_LEVEL` (optional, default `INFO`)

## Per-User API Key Option
- UI includes a top-bar API key field for end users.
- The browser stores this key in local storage and sends it as `X-Straive-Api-Key`.
- Backend uses this per-request key in preference to server `STRAIVE_API_KEY`.
- If user key is empty, backend falls back to `STRAIVE_API_KEY`.

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
1
Open: [http://localhost:8000](http://localhost:8000)

Note:
- Runtime-generated files are written under `tmp_runtime/` in the project by default.
- To prevent uvicorn `--reload` interruptions, run with excludes:
```bash
uvicorn main:app --reload --reload-exclude 'tmp_runtime/*' --reload-exclude 'tmp_runtime/**'
```
- STEP/CAD output files are stored under `tmp_runtime/stepfiles/`.

Put reusable reference images in:
- `assets/` (or the folder configured by `ASSETS_DIR`)

## API Endpoints
- `POST /api/chat`
  - Input: `{ session_id, user_message }`
  - Output: `{ assistant_message, step, spec_summary, required_questions, can_generate_image, can_iterate_image, can_lock, can_generate_cad }`
- `POST /api/image/generate`
  - Input: `{ session_id, prompt }`
  - Output: `{ image_id, image_url_or_base64, version }`
- `POST /api/image/edit`
  - Input: `{ session_id, image_id, instruction_prompt }`
  - Output: `{ image_id, image_url_or_base64, version }`
- `POST /api/version/approve`
  - Input: `{ session_id, version }`
  - Output: `{ message, approved_version }`
  - Action: marks a version from history as approved source for 3D conversion
- `POST /api/cad/model/generate`
  - Input: `{ session_id, prompt }`
  - Output: `{ message, cad_code, code_file, step_file, cached }`
  - Action: sends prompt to Straive chat, generates CadQuery script, executes export to `.step`, caches by approved-image hash + prompt, and returns downloadable files.
- `POST /api/cache/clear`
  - Input: `{}`
  - Output: `{ message, removed_files }`
  - Action: clears image/CAD cache entries.
- `GET /api/session/{session_id}`
  - Output: full session state
- `POST /api/brief/upload` (multipart form-data)
  - Input: `session_id`, `file` (PDF)
  - Output: `{ message, step, spec_summary, required_questions }`
  - Action: extracts design spec from marketing brief PDF without chat input
- `POST /api/session/clear`
  - Input: `{ session_id }`
  - Output: `{ message }`
  - Action: clears chat/spec/baseline/images/approvals/CAD state for the session
- `GET /api/recommendations/{session_id}`
  - Output: `{ count, recommendations }`
  - Action: returns suggested visual refinements for Edit Studio
- `POST /api/assets/index`
  - Input: `{ force_reindex }`
  - Output: `{ indexed_count, total_assets }`
  - Action: runs AI metadata extraction for images in `assets/`, then baseline search at Step 3 uses these records
- `GET /api/assets/catalog`
  - Output: `{ total, items[] }`
  - Action: returns indexed asset metadata for the dedicated Assets DB screen

## Workflow Enforcement
1. Collect mandatory fields (product type, size/volume, material, closure, style).
2. Normalize spec internally.
3. Baseline decision statement.
4. 2D visual iteration only.
5. Approve one version from Edit Studio.
6. Generate STEP CAD from the approved version image.
7. View/open the generated STEP file and download CAD code.

## Example Session Walkthrough
1. User: "Need a cosmetic jar, 50 ml, PP, screw cap, matte premium look"
2. Assistant reaches Step 3 baseline decision.
   - If asset metadata is indexed and a close match exists, app uses that as baseline reference.
   - You can alternatively upload a marketing brief PDF to auto-fill spec fields before chat.
3. User clicks `Generate 2D Concept`.
4. User iterates: "cap taller, matte texture" and clicks `Run Edit`.
5. User approves a specific version in Version History.
6. User goes to Approve & 3D and clicks `Generate STEP CAD`.
7. User downloads CAD Python code and STEP file, and views STEP in the in-app viewer.

## Notes
- Frontend never calls Straive directly.
- All Straive requests are server-side.
- If `STRAIVE_API_KEY` is missing, image endpoints return a safe placeholder preview for local testing.
- Approve & 3D uses LLM-generated STEP CAD (with Three.js + OCCT viewer).
=======
# AI-Powered-Intelligent-Pack-Design



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://code.straive.com/innovation-supply-chain/ai-powered-intelligent-pack-design.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://code.straive.com/innovation-supply-chain/ai-powered-intelligent-pack-design/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
>>>>>>> 60458ae3c31c9f658ae67a5e59cd53d68f869454
