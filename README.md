# Bachelor Cooking

*Helping the single guys survive on more than just Ramen Noodles.*

This is the static version of [bachelorcooking.us](https://bachelorcooking.us). It was converted from WordPress in December 2026 and is built with [Hugo](https://gohugo.io). Cloudflare Pages hosts it.

- 103 recipes and posts are in `content/posts/`, one Markdown file each.
- Photos are in `static/wp-content/uploads/`, at the same paths they had on WordPress.
- Every old URL still works: recipes, `/category/…`, `/tag/…`, `/contact/` and the About page. `static/_redirects` sends old feeds, sitemaps, author pages, login pages and resized-image links to their new homes.

## Adding a recipe

**From the GitHub website (no install needed):**

1. Upload your photos to `static/images/recipes/`. JPEGs about 1600px wide work well.
2. Open `content/posts/`, choose **Add file → Create new file**, and name it `my-recipe-name.md`. The file name becomes the URL.
3. Paste the template from `archetypes/posts.md`, fill it in, and commit.
4. Cloudflare rebuilds and publishes the site in about a minute.

**On your computer:** install Hugo, run `hugo new posts/my-recipe-name.md`, then `hugo server` to preview at http://localhost:1313.

The fields at the top of a recipe:

| Field | What it does |
|---|---|
| `title` | Recipe name |
| `date` | Publish date. The newest recipes show first. |
| `description` | Text shown in Google results and on social shares |
| `categories` | Any of: `breakfast`, `budget-savers`, `delicious-eats`, `dinner-dates`, `one-dish-dinners`, `side-dish`, `slow-cooker`, `tipstricks` |
| `tags` | For example `chicken`, `mexican`, `healthy` (see `content/tags/`) |
| `time`, `servings` | Shown under the title and on recipe cards |
| `featured: true` | Puts the recipe in the homepage **Featured** tab |
| `image` | Card photo |
| `gallery` | Photos in the slideshow at the top of the recipe |

The homepage **Popular** tab lists the recipes in `data/popular.yaml`. To change it, edit that file.

## Settings

The settings are in `hugo.toml`:

- `contactEmail` is the email shown on the Contact page. Leave it empty to hide it.
- `adsenseClient` and `adsenseSlot` are the Google AdSense ads carried over from WordPress. Set `adsenseClient = ""` to turn ads off.

## Hosting (Cloudflare Pages)

| Setting | Value |
|---|---|
| Framework preset | Hugo |
| Build command | `hugo --gc --minify` |
| Build output directory | `public` |
| Environment variable | `HUGO_VERSION` = `0.152.2` |

## Rebuilding from WordPress

The one-time conversion scripts are kept in `tools/wp-export/` for reference.
