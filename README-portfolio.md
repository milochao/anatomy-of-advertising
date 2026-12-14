# Milo Chao — portfolio homepage

The homepage is static HTML. It needs no application server, package install, or runtime build. Search and category filters enhance the page when JavaScript is available; all projects remain visible and usable without JavaScript.

## Edit the catalogue

Edit `projects.json`, then run:

```sh
python3 tools/build_portfolio.py
```

Each project requires `id`, `title`, `category`, `description`, and `url`. Optional fields are `format`, `action`, `note`, `keywords`, and `featured`. Use `note` for a visitor-relevant limitation such as a prototype's simulated scores or a required API key. URLs must use HTTPS or a root-relative path. IDs must be unique. Set at most one project as featured; its `portraits` array requires two named local image paths.

The generator writes `index.html`. Commit the data and regenerated HTML together. The page reads the generated HTML and does not depend on a runtime JSON request. The catalogue file is public source, so keep its contents suitable for publication.

## Assets and integration

- Copy the supplied font masters into `portfolio-assets/fonts/`. The stylesheet uses Schibsted Grotesk 700/900, Courier Prime 400/700, and Martian Mono 400/500.
- The featured project uses the existing `/portraits/ogilvy.png` and `/portraits/bernbach.png` assets. It displays those original engravings with an ultramarine CSS treatment.
- The initial Anatomy of Advertising link is `/anatomy-of-advertising/`. Preserve the existing experience at that path, with root-relative asset and API paths.
- `portfolio-assets/portfolio.css` controls the presentation. `portfolio-assets/portfolio.js` handles search/filtering only.
- Keep public project cards in `projects.json`. The catalogue is curated; it never imports all GitHub repositories automatically.

## Accessibility and behavior

The page provides semantic landmarks, keyboard focus states, a skip link, labelled search and filters, a live results message, a reset action, reduced-motion support, and legible phone typography. Each project has one link; external destinations are identified as opening a new tab. The HTML is meaningful without JavaScript.
