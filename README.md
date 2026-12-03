# AI training recipes

Drupal recipes for *A Hands-On Introduction to Drupal AI*, a DrupalHelps course.

| Recipe | What it does |
|---|---|
| [drupalhelps_ai_starter](recipes/drupalhelps_ai_starter) | Everything the labs start from: an Article content type, a Topics vocabulary, 10 articles, 15 images in the media library, 2 test editors, the Editorial workflow, and the PII and prompt safety guardrail sets (created, not attached) |

## Apply the starter recipe

Install and enable the course modules, connect a provider, and set a default chat model first. The guardrail recipes inside it stop without one. Then, from your Drupal project root:

```bash
git clone --depth 1 https://github.com/imrodmartin/ai-training.git ai-training
drush recipe "$PWD/ai-training/recipes/drupalhelps_ai_starter"
drush cr
```

The sample content is about Riverside Public Library, a made-up library. The photos are public domain or CC0, from Wikimedia Commons. Sources are in the recipe's README.
