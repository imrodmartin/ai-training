# AI training recipes

Drupal recipes for *A Hands-On Introduction to Drupal AI*, a DrupalHelps course.

| Recipe | What it does |
|---|---|
| [drupalhelps_ai_starter](recipes/drupalhelps_ai_starter) | Sample content for the labs: an Article content type, a Topics vocabulary, 10 articles, 15 images in the media library, and 2 test editors |

## Apply the starter recipe

From your Drupal project root:

```bash
git clone --depth 1 https://github.com/imrodmartin/ai-training.git ai-training && vendor/bin/drush recipe "$PWD/ai-training/recipes/drupalhelps_ai_starter" && vendor/bin/drush cr
```

The sample content is about Riverside Public Library, a made-up library. The photos are public domain or CC0, from Wikimedia Commons. Sources are in the recipe's README.
