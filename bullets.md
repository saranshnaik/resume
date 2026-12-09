# Bullet bank

Every bullet I could use, each with a stable ID. **This is the single source of truth:**
`tools/build_bank.py` turns this file into LaTeX macros, and the master and variants only
reference IDs (`\B{id}`), never bullet text. Edit a bullet here, and every resume using it changes.

## Format (the parser relies on it)

- Entry heading: ``### `entry-id` Title``
- Entry metadata: one line `> key: value | key: value`.
  Jobs: `role`, `org`, `date`, `place`. Projects: `tech`, `link`, `date`, optional `note`.
- Bullet: ``- `bullet-id` [tags] text``. One line per bullet.
- Tags are hints for choosing: `ml`, `sde`, `sec`; `master` = master resume only; `hold` = do not use anywhere.
- Text: plain text, `**bold**` allowed. `%`, `&`, `#`, `_`, `<`, `>`, `~`, `→`, `×`, `ε`, `≥` are converted for LaTeX.
- Lines starting `> todo:` / `> source:` are notes for you; they are not printed.

Sources: **Dec26** = `resumes/Saransh_Resume_Dec26.pdf`, **IIITV** = `resumes/IIITV_Resume_Nov26.pdf`,
**README** = that repo's README (read 2026-12-09). Numbers come only from these or from you.

---

## Experience

### `infobeans` InfoBeans Technologies Ltd.
> role: Python – AI/ML Intern | org: InfoBeans Technologies Ltd. | date: May 2026 – Jun 2026 | place: Pune, MH, India
> source: Dec26, IIITV, MeetingSummarizer README. Numbers user-confirmed 2026-12-09.

- `ib-system` [ml,sde] Built an AI meeting summarization and action-item extraction system end-to-end using **FastAPI, Ollama, and Next.js**, processing a 45-min meeting in ~5 min on local models
- `ib-agents` [ml,sde,sec] Designed a **four-agent pipeline** (planning, execution, reflection, validation) that verifies each action item 3 times before execution, cutting false-positive action items from 5 to 0 across 4 test meetings
- `ib-ui` [sde] Built an optimistic UI with <300 ms **WebSocket** status updates and an admin dashboard for prompt versioning
- `ib-integrations` [sde,sec] Connected agents to Gmail, Google Calendar and Tasks to act on user-approved items; secured the API with JWT auth
- `ib-stack` [sde] Containerized 5 services (Next.js, FastAPI, PostgreSQL, Ollama, model init) with Docker Compose; Alembic migrations
- `ib-transcribe` [ml] Transcribed audio, video and URL inputs with Faster-Whisper, chunking long transcripts for a local LLM
- `ib-scrape` [ml] Created a dataset for an internal project by scraping and processing data from eight websites
> todo: ib-scrape: how many rows/records? (not answered yet)

### `ta` Teaching Assistant
> role: Teaching Assistant – Basic Electronics II & Digital Logic Design | org: IIIT Vadodara | date: Jan 2026 – Nov 2026 | place: Gujarat, India
> source: Dec26 (dates), IIITV (second bullet)

- `ta-labs` [ml,sde,sec] Assisted 130+ students during electronics lab sessions with circuit analysis, debugging, and experiments
- `ta-assess` [master] Supported a class of 130+ students with laboratory work, quizzes, presentations, and lab examinations

### `beats` Beats Dance Club
> role: Secretary & Joint Secretary | org: Beats Dance Club, IIIT Vadodara | date: Aug 2024 – Jul 2026 | place: Gujarat, India
> source: IIITV

- `beats-event` [master] Organized Nrityakala 2k25 & 2k26, the flagship event of the annual cultural fest Stavya

---

## Publications

### `pub-ettis` User-Driven Query Sanitisation for Interactive Chatbots using Fine-Tuned Sequence-to-Sequence Models
> venue: ETTIS 2026 | date: ETTIS 2026
> source: Dec26, IIITV. Accepted; publication expected Jan 2027 (tentative).

- `pub-ettis-note` [ml,sde,sec] Accepted; publication expected Jan 2027. Based on the Accidental Data Leakage Prevention project

---

## Projects

### `adlp` Banking Chatbot – Accidental Data Leakage Prevention
> tech: Python, Flask, T5-small | link: https://github.com/saranshnaik/sem5-design-project | date: Nov 2025
> source: Dec26, IIITV, sem5-design-project README (per-entity table from res1.png)

- `adlp-paper` [ml,sde,sec] Accepted as a research paper at **ETTIS 2026**; publication expected Jan 2027
- `adlp-acc` [ml,sec] Fine-tuned a **T5-small** model to detect PII in user queries, achieving **89.3%** detection accuracy
- `adlp-entity` [ml,sec] Reached 99–99.9% tagging accuracy on account numbers, phone numbers and names and 94% on emails (**89.3%** average over 6 entity types)
- `adlp-pipeline` [ml,sec] Built a query sanitization pipeline that strips sensitive data and rephrases flagged queries before they reach the LLM
- `adlp-sim` [ml,sec] Kept responses to sanitized queries above **0.70 cosine similarity** to responses on the original queries, preserving intent
- `adlp-docker` [sde,sec] Packaged as a non-root, CPU-only Flask/gunicorn container with the 231 MB model mounted at runtime (never baked in) and a CI smoke test

### `mlpipeline` Churn Prediction ML Pipeline
> tech: scikit-learn, MLflow, FastAPI, Next.js | link: https://github.com/saranshnaik/MLPipeline | date: Nov 2026
> source: MLPipeline README. Live demo: https://ml-pipeline-phi.vercel.app

- `mlp-model` [ml] Trained a churn classifier on **7,043 customers**: **0.854 ROC-AUC** and 81.2% accuracy on a 1,409-customer hold-out
- `mlp-registry` [ml,sde] Tracked runs in **MLflow**, promoting a model to champion only when hold-out ROC-AUC improves; the API loads it
- `mlp-api` [sde,sec] Served predictions via **FastAPI** with strict validation (trained categories, numeric ranges, no unknown fields)
- `mlp-ci` [ml,sde] Wrote **37 offline tests** and GitHub Actions CI (tests, lint, build); deployed free-tier on Render, Vercel and DagsHub
- `mlp-sec` [sec] Replaced pickle with safe **skops** serialization and kept secrets and model weights out of the Docker image

### `rl` Warehouse Robot RL Agent
> tech: PyTorch, Gymnasium, Stable Baselines3 | link: https://github.com/saranshnaik/RLProject | date: Nov 2026
> source: RLProject README

- `rl-headline` [ml] Trained a **MaskablePPO** agent (grid CNN, potential-based reward shaping, 3-stage curriculum) reaching **99–100% success** on unseen layouts at 0.93 efficiency vs 0.89 for a greedy planner (5 seeds, 5M steps)
- `rl-env` [ml,sde] Built **Warehouse-v0**, a procedurally generated Gymnasium environment with train/test layout splits and an exact optimal planner as the efficiency baseline
- `rl-scratch` [ml] Wrote **DQN and PPO from scratch**; PPO is within ~2% of Stable Baselines3 on LunarLander (IQM 250.6 vs 255.9)
- `rl-ablate` [ml] Ablations: action masking is essential (0% success without it); the curriculum lifts success from 57% to 99%
- `rl-hack` [ml,sec] Reproduced **reward hacking** with a deliberately hackable shaping mode: at a 10× bonus, agents farmed reward and delivered nothing (0% success)
- `rl-optuna` [ml] Ran 27 **Optuna** trials (99% vs 12% held-out success over defaults on a small setting); reported IQM with bootstrap CIs in a 5-page Streamlit dashboard

### `mis` GPS Trip Distance & Billing Engine
> tech: Java 21, Spring Boot, PostgreSQL | link: https://github.com/saranshnaik/MISDistanceReconstruction | date: Nov 2026
> note: hiring case study. Do NOT name the company on a resume; never list as experience.
> source: MISDistanceReconstruction README
> todo: confirm the assignment terms allow a public repo; if not, make it private and drop the link.

- `mis-engine` [sde] Built a billing engine that rebuilds billable kilometres from noisy GPS pings, recording the rule behind every segment
- `mis-bench` [sde] Processed **10,000 trips** (~1,500 pings each) at **6,627 trips/s** on 16 threads; totals match 1-thread runs to the mm
- `mis-cache` [sde] Cut routing-provider calls from 46,741 to 108 (**99.8% fewer**) with cell-based caching and batching
- `mis-resilience` [sde] Added a circuit breaker with degraded mode and auto-recompute; a failure-injection test kills the provider mid-run
- `mis-sec` [sec,sde] Enforced **tenant isolation** with signed tokens and roles, tested against forged/expired tokens; no PII in errors or logs
- `mis-tests` [sde,sec] Wrote **240 tests**, including concurrency tests (16 threads on one cache entry, 20 on one breaker probe)

### `presenceai` PresenceAI – Adaptive Phubbing Detection
> tech: Kotlin, Android, Gemini API | link: https://github.com/saranshnaik/presenceai | date: Mar 2026
> source: Dec26, IIITV, presenceai README
> todo: dataset size (filename says 56k; not confirmed); README notes 3 of 68 unit tests fail, so no test count is claimed.

- `pai-lr` [ml,sde] Built an Android app tracking usage and notification signals, with **online logistic regression** estimating user state
- `pai-bandit` [ml] Picked nudge strategies with an **ε-greedy multi-armed bandit**; Gemini personalizes nudges, feedback drives learning
- `pai-hack` [ml,sde,sec] Ranked **Top 10 of 100+ teams** at HackCrux 2026 (36-hour hackathon, LNMIIT Jaipur)
- `pai-kotlin` [sde] Wrote the ML and RL components in plain Kotlin (no ML library) with a Jetpack Compose UI and a Docker-based APK build in GitHub Actions

### `rag` RAG-Powered Document Q&A System
> tech: Python, LangChain, Ollama, ChromaDB | link: https://github.com/saranshnaik/ragproject | date: Jun 2026
> source: Dec26, IIITV, ragproject README
> todo: no evaluation numbers. Dec26/IIITV say sources are shown; README says sources are retrieved but not displayed in the chat UI. Wording below says "retrieval" only.

- `rag-pipeline` [ml] Built an end-to-end **RAG** pipeline for PDFs: ingestion, chunking, embeddings, ChromaDB, local-LLM answers
- `rag-arch` [ml,sde] Designed a modular ingestion/retrieval/generation architecture with source-document retrieval for transparency
- `rag-params` [ml] Used 1,000-char chunks (200 overlap), bge-small embeddings, MMR top-6 retrieval and gemma3:4b on Ollama
- `rag-private` [sec] Kept documents private by running embeddings, vector search and generation fully locally; shipped as a non-root multi-stage Docker image

### `minidocker` MiniDocker – Lightweight Container Runtime
> tech: C, Linux, Namespaces | link: https://github.com/saranshnaik/sem5-os-project | date: Nov 2025
> source: Dec26, IIITV, sem5-os-project README
> todo: Dec26 mentions pivot_root; README shows chroot only. Bullets use chroot.

- `md-runtime` [sde,sec] Built a container runtime from scratch in ~400 lines of **C** with Docker-like build, run and images commands
- `md-ns` [sde,sec] Isolated processes with Linux **PID, mount and UTS namespaces** via clone() and chroot into the image root
- `md-build` [sde] Built images from minimal Dockerfiles by compiling static binaries; containers run as PID 1 with a custom hostname

### `alumni` Alumni Connect Portal
> tech: Next.js, React, MySQL, JWT | link: https://github.com/saranshnaik/sem4-se-project | date: Apr 2025
> source: Dec26, sem4-se-project README
> todo: Dec26 lists FastAPI + real-time WebSocket messaging; the repo shows Next.js API routes + MySQL and no WebSockets. Confirm before using the Dec26 wording (`alumni-dec26`).

- `alumni-platform` [sde] Built a full-stack alumni–student–faculty portal (profiles, posts, events, messages, reports) on a 7-table MySQL schema
- `alumni-rbac` [sde,sec] Implemented **role-based access** for 4 roles with admin-approved sign-ups, bcrypt passwords and JWT cookies
- `alumni-dec26` [master] Built a full-stack alumni–student mentorship platform with real-time WebSocket messaging, posts, and profiles

### `tutorconnect` TutorConnect
> tech: Next.js, MySQL, JWT | link: https://github.com/saranshnaik/sem4-dbms-project | date: Apr 2025
> source: sem4-dbms-project README (DBMS course). Date assumed = semester 4.

- `tc-booking` [sde] Built a tutor-booking web app on a relational MySQL schema with a role-enforced booking workflow (pending, accepted, declined, completed, cancelled)

### `nerf` Tiny-NeRF – Novel View Synthesis
> tech: Python, TensorFlow | link: https://github.com/saranshnaik/sem5-ai-project | date: Nov 2025
> source: sem5-ai-project README (numbers from the project report). Two-person project.

- `nerf-impl` [ml] Implemented a **Neural Radiance Field** (positional encoding, 8×256 MLP with skip connection, differentiable volume rendering) that trains on a CPU from 60 images
- `nerf-metrics` [ml] Reached **24.57 dB PSNR**, 0.863 SSIM and 0.164 LPIPS on a held-out view after 2,000 iterations

### `zira` Zira – Desktop Voice Assistant
> tech: Python, OOP | link: https://github.com/saranshnaik/sem3-oops-project | date: Nov 2024
> source: sem3-oops-project README. Date assumed = semester 3.

- `zira-cmd` [master] Designed a speech-driven desktop assistant around the Command pattern (one class per capability: Wikipedia, weather, WhatsApp, screenshots and more), with 9 unit tests

### `fssim` File System Simulator
> tech: C | link: https://github.com/saranshnaik/sem2-it-project | date: Apr 2024
> source: sem2-it-project README. Team project. Date assumed = semester 2.

- `fs-shell` [master] Built an in-memory file-system shell in C with 11 commands using trees, linked lists, and sort + binary search

### `ems` Employee Management System
> tech: C | link: https://github.com/saranshnaik/sem1-it-project | date: Nov 2023
> source: sem1-it-project README. Team of five. Date assumed = semester 1.

- `ems-core` [master] Built a file-backed employee records manager in C with search, salary and pay-slip calculations and company statistics

### `synapse` AI Lab Assignments (CS367)
> tech: Python, MATLAB, R | link: https://github.com/saranshnaik/Synapse3-AI-labs | date: Nov 2025
> source: Synapse3-AI-labs README. Group work.

- `syn-labs` [master] Implemented 8 labs across search, local search, simulated annealing, Bayesian networks, HMMs, Hopfield networks, bandits and value iteration

### `vizparts` CAD vs Real – Part Presence Check
> tech: Python, DINOv2 | link: https://github.com/saranshnaik/VizExpertsSubmission | date: Dec 2026
> note: hiring assignment. Master only; do not name the company.
> source: VizExpertsSubmission README

- `viz-result` [master] Detected missing parts from CAD references using DINOv2 features and an ensemble of 5 small classifiers: 59 of 64 part checks correct across 5 photos

### `drivesort` DriveSort
> tech: Python, rclone | link: https://github.com/saranshnaik/DriveSort | date: Dec 2026
> source: DriveSort README

- `ds-core` [master] Built rule-based, reversible Google Drive cleanup: read-only inventory, dry run, logged server-side moves and a generated undo script; nothing is ever deleted

### `lifeops` life-ops
> tech: Python, GitHub Actions | link: https://github.com/saranshnaik/life-ops | date: Dec 2026
> source: life-ops README (repo is private; link will not open for others)

- `lo-core` [master] Automated 3 scheduled GitHub Actions jobs (careers watcher, deadline reminders, arXiv LLM-security digest) that push phone notifications, with CI validating the YAML config

### `portfolio` Portfolio Website
> tech: Next.js, TypeScript, SQLite | link: https://github.com/saranshnaik/portfolio | date: Oct 2026
> source: portfolio README

- `pf-core` [master] Built a portfolio with a password-protected admin panel editing SQLite-backed content, exported as a static site to GitHub Pages

### `codealert` CodeAlert
> tech: Kotlin, Jetpack Compose, Room, Firebase | link: none (private) | date: Nov 2026
> note: HOLD. Not to be used anywhere until published. Master resume only, in the HOLD section.
> source: read-only look at the private CodeAlert repo (file names only)

- `ca-core` [hold] Built an Android app that tracks Codeforces, LeetCode, AtCoder and CodeChef contests and schedules exact alarms before they start
- `ca-net` [hold] Hardened networking with retry, circuit-breaker and rate-limiter layers, input sanitization and a migrated Room database

---

## Achievements and certifications

### `achievements` Achievements and Certifications
> source: Dec26, IIITV

- `ach-hackcrux` [ml,sde,sec] **HackCrux 2026:** Ranked in the Top 10 out of 100+ teams in a 36-hour hackathon with PresenceAI
- `ach-nvidia` [ml,sde,sec] **NVIDIA:** Fundamentals of Deep Learning Certification (Oct 2025)
