# Eleven Forward prelaunch site

The static teaser is based on Eleven Forward Storefront Redesign (theme 191734513863), the active theme on Wear Eleven Forward Preview. Its homepage copy, styles, and images came directly from Shopify. The hero uses the original dumbbell carry campaign photo with a mobile crop. The site previews the products and links to Eleven Forward’s social profiles for launch updates.

To preview locally, run `python3 -m http.server 4173 --bind 127.0.0.1 --directory dist` from this directory and open `http://127.0.0.1:4173/`.

In Cloudflare Pages, connect the repository, select `main` as the production branch, leave the build command empty, and set the build output directory to `dist`.
