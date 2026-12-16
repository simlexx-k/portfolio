# Simon Kiptoo Kosgei — Portfolio

Personal portfolio for applied data science, machine learning research, and software engineering, built with Next.js and Once UI Magic Portfolio.

## Run locally

```bash
git clone https://github.com/simlexx-k/portfolio.git
cd portfolio
npm install
cp .env.example .env.local
npm run dev
```

Open http://localhost:3000. Use Node.js 22 LTS or later.

## Customize

- `src/resources/content.tsx`: biography, experience, skills, social links and navigation labels.
- `src/resources/once-ui.config.ts`: theme and active routes.
- `src/app/work/projects/*.mdx`: case studies. Use title, publishedAt, summary, tag, and optional link/images.
- `src/resources/custom.css`: minimal style overrides and reduced-motion support; the original Once UI theme and animations are preserved.
- [Project visuals](docs/project-visuals.md): sources, carousel assets and regeneration instructions.
- `public/images/avatar.jpg`: replace the initials mark with an approved headshot if desired.
- `public/images/og/home.jpg`: branded share image.

Set `NEXT_PUBLIC_SITE_URL` to the canonical production domain when deploying. Set `NEXT_PUBLIC_CONTACT_EMAIL` only if you want a public email link. The blog and gallery are disabled until original posts or images are available.

## Verify

```bash
npm run build
```

## Attribution and license

Adapted from [Magic Portfolio](https://github.com/once-ui-system/magic-portfolio) by Once UI / Lorant One, with updated content, visual styling and metadata. Original template is distributed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); attribution is required. See [LICENSE](LICENSE). Commercial use requires an appropriate license from Once UI.
