# Forward Coffee

**Move Forward, One Sip at a Time.**

FORWARD COFFEE is a beverage brand built from simple steps and growing through learning, exploration, and better quality.

This repository contains the source code for the official FORWARD COFFEE website.

## About the Project

The website introduces the brand, its drinks, and its everyday-lifestyle character. It is not an online ordering platform, a roastery, or a coffee-education/publication site.

## Brand Identity

| Element | Description |
|---|---|
| Brand | Forward Coffee |
| Primary Tagline | Good Things Ahead. |
| Supporting Tagline | Move Forward, One Sip at a Time. |
| Positioning | Freshly Made, Ready to Go. |
| Philosophy | Keep Growing, Keep Moving Forward. |
| Personality | Calm and confident, warm and approachable, premium minimalist |
| Target Audience | Gen Z and everyday coffee enthusiasts |
| Price Range | IDR 15,000 – 25,000 |
| Visual Direction | Clean, Minimalist, Editorial |
| Color Direction | Cream, Beige, Brown, Forest Green |

## Website Features

- **Home** — Hero, brand introduction, featured menu, brand values, journal teaser, community, and contact.
- **About** — Brand story, vision, mission, beliefs, and promise.
- **Coffee Journal** — A space for light stories and everyday moments (entries to be added only when real content exists).
- **Coffee Community** — A section on the home page inviting customers to share and grow with the brand.
- **Responsive Design** — Optimized for desktop and mobile experiences.

## Technology Stack

- HTML5
- CSS3
- JavaScript
- Tailwind CSS
- Node.js / npm

## Project Structure

```text
forward-coffee/
├── assets/                         # Images and visual assets
├── src/                            # Source code
├── index.html                      # Main landing page
├── about.html                      # Brand information
├── article.html                    # Redirect stub to journal.html (safe to delete)
├── journal.html                    # Coffee journal
├── scripts/build.mjs               # Builds the public folder (dist/)
├── social-media/                   # Social media design work (not published)
├── dist/                           # Build output — this is what gets hosted
├── package.json                    # Project dependencies
├── package-lock.json               # Dependency lockfile
├── tailwind.config.js              # Tailwind configuration
└── .gitignore                      # Git ignored files
```

## Getting Started

### Prerequisites

- Node.js
- npm
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/buleyyy/Forwardcoffe_.git
```

Navigate to the project directory:

```bash
cd Forwardcoffe_
```

Install dependencies:

```bash
npm install
```

### Running the Project

Check available scripts:

```bash
npm run
```

Run the development script configured in `package.json`.

After changing HTML classes, rebuild the stylesheet:

```bash
npm run build:css
```

Alternatively, open `index.html` using a local development server such as VS Code Live Server.

## Publishing the Website

Only the website is published. The design folders (`social-media/`) and the unused photos stay out of the deploy.

Build the public folder:

```bash
npm run build
```

This writes `dist/` with the pages, the compiled stylesheet, the scripts and only the images the pages use.

### Netlify (auto deploy)

The site deploys from GitHub. Netlify runs the same build on every push to `main`.

- Build command: `npm run build` (set in `netlify.toml`)
- Publish directory: `dist`

To update the website: change a file, commit it, and push to `main`. Netlify rebuilds and publishes in about one minute.

Photos go into `assets/potential/`. Git ignores `assets/` by default, so a new photo must be added by hand:

```bash
git add -f assets/potential/your-photo.jpg
```

You can also upload `dist/` by hand: drag the folder to Netlify Drop (`https://app.netlify.com/drop`) or run `npx vercel dist --prod`.

Run `npm run build` again after you change a page, an image or a style.

## Development Principles

The development of Forward Coffee follows several principles:

1. **Brand Authenticity** — Maintain a consistent and recognizable brand identity.
2. **Simplicity** — Prioritize clean layouts and intuitive navigation.
3. **Content Quality** — Deliver useful, relevant, and engaging coffee information.
4. **Consistency** — Maintain visual and content consistency across all pages.
5. **User Experience** — Ensure a smooth experience across different devices.

## Repository Guidelines

- Keep production source code and assets organized.
- Do not commit `node_modules` or environment files.
- Keep local AI reference materials outside the public repository.
- Use meaningful commit messages.
- Maintain consistency with the established brand guidelines.

## Commit Convention

| Prefix | Description |
|---|---|
| `feat:` | New features |
| `fix:` | Bug fixes |
| `style:` | UI and styling changes |
| `refactor:` | Code restructuring |
| `docs:` | Documentation updates |
| `chore:` | Configuration and maintenance |

## Project Status

**Development in Progress**

This project is continuously evolving as Forward Coffee develops its digital brand presence and coffee content platform.

## Repository

GitHub: https://github.com/buleyyy/Forwardcoffe_

---

**Forward Coffee**

*Move Forward, One Sip at a Time.* 