# OMNI ULTRA (CODE): Prompt Template Guide

How to fill in the **Full Project Brief & Specification Template**. Models: PRIME, APEX, CORE, MINI, NANO.

## How to use

1. Copy the template and fill in the fields that apply.
2. Leave a field blank if you have no preference, or write `Your choice` to let the AI decide.
3. Write `None` when you do not want something at all.
4. Send the filled template together with your OMNI ULTRA pack.

**Minimum to fill in:** model tier, task type, project name, main purpose, tech stack, core features and success criteria. A bug fix also needs the existing code context.

**Never paste** passwords, API keys, tokens or real user data.

The examples below follow one sample project, a simple expense tracker.

## 1. Model & Execution Control

| Field | What to write | Example |
|---|---|---|
| Selected tier | The OMNI ULTRA tier you are using | CORE |
| Task type | New build, refactor, feature, bug fix or migration | New build |
| Execution mode | All at once, in steps, or plan before code | Plan first, then code |
| Token / output preference | How long the answers should be | Balanced |
| Code style & comments | How much the code should explain itself | Minimal comments |

## 2. Project Identity & Overview

| Field | What to write | Example |
|---|---|---|
| Project name | The display name | PesoTrack |
| Folder name | Short, lowercase, no spaces | pesotrack |
| Project type | What kind of product it is | Web app |
| One-line summary | The product in one sentence | Track daily spending on a phone |
| Main purpose | The problem it solves | People forget where money goes |
| Users & roles | Who uses it and what each can do | One user per device |
| Success criteria | Checks that prove it is done | Add, edit and delete work offline |

## 3. Tech Stack, Runtime & Architecture

| Field | What to write | Example |
|---|---|---|
| Architecture | How the code is organized | Modular |
| Frontend framework | Name and version | React 19 with Vite |
| Language | Main programming language | JavaScript |
| Styling | How the app is styled | Plain CSS |
| State management | How data is shared between screens | Context |
| Backend / runtime | Server side, if any | None |
| Database & client | Where records are saved | LocalStorage |
| File storage | Where uploads go | None |
| Authentication | How users sign in | None |
| Integrations | Outside services and SDKs | None |
| Package manager | Tool that installs packages | npm |
| Mobile wrapper | Only if you need an app package | None |

## 4. Folder & File Structure

| Field | What to write | Example |
|---|---|---|
| Root layout | Main folders you want | src/components, src/lib |
| Single or multi-file | One file or a full project | Multi-file |
| Naming | How files and variables are named | PascalCase components |
| Protected files | Files that must not change | wrangler.toml |

## 5. Data Model & Storage Schema

| Field | What to write | Example |
|---|---|---|
| Core entities | The main things you store | Expense, Category |
| Fields & relationships | Each entity's details and links | Expense: id, amount, date, categoryId |
| Seed data | Test data, clearly marked as fake | 3 sample categories |
| Offline / sync | What must work without internet | Everything |
| Backup / export | Formats for saving or loading data | JSON and CSV |

## 6. Pages, Routes & User Flows

| Field | What to write | Example |
|---|---|---|
| Public pages | Pages anyone can open | Home, History, Settings |
| Protected pages | Pages that need sign-in | None |
| Admin views | Screens for managers | None |
| Primary journey | Steps to the main goal | Open, tap Add, enter amount, save |
| States | What shows when empty, loading or failed | Empty list message with Add button |

## 7. Features & Functional Requirements

| Field | What to write | Example |
|---|---|---|
| Core (must have) | Without these it is not usable | Add, edit, delete expenses |
| Secondary (should have) | Valuable but can follow | Monthly chart |
| Optional (nice to have) | Ideas for later | Budget alerts |
| Search & sorting | How lists are found and ordered | Newest first, filter by category |
| Notifications | Alerts, emails or live updates | None |

## 8. API & Integration Contracts

Write `None` if the project has no server or outside API.

| Field | What to write | Example |
|---|---|---|
| Endpoints | Method, route and purpose | GET /expenses, list records |
| Payloads | Data sent and returned | amount (number), date (text) |
| Errors | Error shape and status codes | 400 with a message |
| Limits & retries | What happens when a call fails | Retry once, then show an error |

## 9. UI, UX, Design System & Motion

| Field | What to write | Example |
|---|---|---|
| Theme | Dark, light or system | System |
| Colors | Main and accent colors | Deep green, amber accent |
| Style & mood | The overall look | Minimal |
| Typography | Heading, body and code fonts | Inter for all |
| Icons | Icon set | Lucide |
| Density | How tight the spacing is | Comfortable |
| Responsive priority | Which screen comes first | Mobile-first, from 360px |
| Motion | How much movement | Subtle |
| Accessibility | Targets the app must meet | Readable contrast, visible focus |
| References | Links or apps you like | A link to a design you like |

## 10. Security, Privacy & Constraints

| Field | What to write | Example |
|---|---|---|
| Sensitive data | What must be protected | Spending records |
| Authorization | Who can access what, checked where | Not needed, single device |
| Validation | How input is checked | Amount must be above zero |
| Protections | Web security needs | No unsafe HTML |
| Performance | Size and device limits | Fast on a low-end Android |
| Avoid | Things the AI must not do | No paid services |

## 11. Testing, QA & Verification

| Field | What to write | Example |
|---|---|---|
| Scope | Kinds of testing wanted | Manual checklist |
| Edge cases | Unusual situations to handle | Zero amount, very long note |
| Targets | Browsers and devices | Chrome on Android |
| Commands | Lint, format and type checks | npm run lint |

## 12. Deployment, Git & Environment

| Field | What to write | Example |
|---|---|---|
| Repository URL | Where the code lives | Your repository link |
| Branch | Branch to push to | main |
| Commit convention | Message style | feat:, fix: |
| Hosting | Where it goes live | Cloudflare |
| Build & output | Command and folder | npm run build, dist |
| Environment variables | Names only, never values | None |
| CI/CD & notes | Automation or release notes | None |

## 13. Delivery & Handoff Notes

| Field | What to write | Example |
|---|---|---|
| Deliverables | What you want to receive | Code, setup guide, README |
| Starting point | Empty folder or existing code | Empty folder |
| Known issues | Bugs or old decisions to know | None |
| Extra instructions | Anything else | Send code as terminal pastes |

## Tips for better results

- Be specific: "filter by month" is clearer than "good filtering".
- Make success criteria testable.
- Put must-haves in core features and keep the list short.
- For a bug, give the exact error, the steps and what you expected.
- If two fields conflict, say which one wins.
