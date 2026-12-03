# DrupalHelps AI course starter recipe

Sample content for *A Hands-On Introduction to Drupal AI*. Students apply it in Module 0, right after `drush en`.

All of it is about Riverside Public Library, a made-up library. The manual uses the same example.

## What it adds

It's the only recipe students run. It needs a default chat model first (see below).

- **Article content type** with Body and Image fields. The labs use Article everywhere, and some installs, such as Drupal CMS, don't have one.
- **Basic HTML text format** with CKEditor 5. The article bodies use it, so in Lab 3a students add the AI Tools button to Basic HTML.
- **Topics vocabulary**, left empty. The taxonomy steward agent fills it in Lab 5.
- **Tags vocabulary**, which Lab 5 uses to test that the agent stays out of it.
- **Editorial workflow** from core. Lab 4 applies it to Article. Standard Drupal 11 doesn't include one.
- **Guardrails**: the AI module's `ai_recipe_guardrails_pii` and `ai_recipe_guardrails_prompt_safety` recipes, 14 guardrails in 3 sets. They're created but not attached, so nothing is checked until students attach them in Lab 2a.
- **10 articles**, each written with a lab in mind:

  | # | Article | Used in |
  |---|---|---|
  | 1 | Summer Reading Challenge opens June 7 | SEO (9) |
  | 2 | Library card eligibility and renewal | Plain language (4). Written dense on purpose |
  | 3 | No more overdue fines starting January 1 | SEO (9), tags (9C) |
  | 4 | Meeting room reservation policy | Tone (3a). Written dense on purpose |
  | 5 | Free tax help at the Main Branch | Names a staff contact with email and phone, so the PII set fires on it once Lab 2a attaches it |
  | 6 | Borrow e-books and audiobooks with your library card | Near-duplicate topics (5) |
  | 7 | Digital library: downloading books to your device | Near-duplicate topics (5) |
  | 8 | Homework help for students in grades 3 to 12 | Tags (9C) |
  | 9 | Library Board approves 2027 budget | "Keep every fact" checks. Full of numbers |
  | 10 | Eastside Branch renovation: what to expect | SEO (9) |

- **15 images in the media library**, 3 for each row of Lab 9B's tally table. Alt text is left empty on purpose so the bulk alt text tool has work to do.
  - Photos of people: 3 photos
  - Charts and infographics: visits chart, budget chart, summer reading infographic
  - Logos and icons: library logo, Wi-Fi icon, a purely decorative leaf border
  - Buildings and places: 2 photos and a branch map
  - Screenshots: catalog search, digital loans, room booking
- **2 test editors**, `test_editor` and `test_editor_2`, with the Content editor role. They have no passwords. Log in with `drush uli --name=test_editor`. Lab 9E sets AI Metering quotas on both.

Applying the recipe twice is safe. Content that already exists is skipped.

### Order matters

The prompt safety recipe checks for a default chat model and stops with "The operation type 'chat' does not have a default model" if there isn't one. So the manual's Setup runs it last: install modules, enable them, connect the provider and set default models, then this recipe.

The guardrail recipes are referenced as `../recipes/...`, relative to the web root, because Composer installs them into the project's `recipes/` folder. That assumes the docroot is `web/`, as on Drupal Forge.

## Photos

10 of the 15 images are drawn by `tools/draw_images.py`. The other 5 are real photos, because the point of Lab 3b and 9B is that the model can't know who is in a photo or what event it shows. Drawings would hide that.

The photos come from Wikimedia Commons, scaled to 1600 pixels wide. All are public domain or CC0, so no attribution is required, but here are the sources:

| File | Shows | Licence and source |
|---|---|---|
| `photo-volunteers-tree-planting.jpg` | Volunteers planting in a woodland | Public domain, U.S. Fish and Wildlife Service. [Commons](https://commons.wikimedia.org/wiki/File:Chicago_Burnham_Corridor_Volunteers_planting_(13984713420).jpg) |
| `photo-storytime.jpg` | Storytime with children on beanbags | Public domain, U.S. Air Force. [Commons](https://commons.wikimedia.org/wiki/File:RAF_Mildenhall_library_holds_storytime_for_Native_American_Indian_Heritage_Month_(8121713).jpg) |
| `photo-tax-help.jpg` | 2 people filling in tax forms | Public domain, U.S. Marine Corps. [Commons](https://commons.wikimedia.org/wiki/File:USMC-100505-M-9234B-001.jpg) |
| `photo-main-branch.jpg` | Outside of a modern library | CC0. [Commons](https://commons.wikimedia.org/wiki/File:Temecula_Public_Library_Exterior.jpg) |
| `photo-reading-room.jpg` | Inside a small public library | Public domain. [Commons](https://commons.wikimedia.org/wiki/File:Stevenson_Washington_public_library_interior.jpg) |

The tax-help photo shows 2 people in military uniform, so the model will likely call them service members. That's useful in Lab 9B: the AI draft is accurate but wrong for the library page, and a person has to fix it.

To swap a photo, replace the file in `images/` with a JPEG of the same name and run `python3 tools/build.py`. Use only photos you own or that are licensed for reuse.

## Change the content

Edit `tools/content.py`, then run `python3 tools/build.py`. Don't edit `content/` by hand: the build replaces it.

To redraw the charts, logo, map, and screenshots, run `python3 tools/draw_images.py`. It needs Pillow and matplotlib.

## Get it to students

The recipe is published at <https://github.com/imrodmartin/ai-training>. Students run step 4 of the manual's Setup from their project root:

```bash
git clone --depth 1 https://github.com/imrodmartin/ai-training.git ai-training
drush recipe "$PWD/ai-training/recipes/drupalhelps_ai_starter"
drush cr
```

Keep `"$PWD/..."`: Drush reads a relative recipe path from the web root, not from where you are, so a bare relative path fails with "is not a directory". If `drush` isn't on the path, use `vendor/bin/drush`.

To change the content, edit it here, rebuild, and push to that repository. Students who clone after that get the new version.

## Tested

- 3 December 2026, Drupal Forge's Drupal 11 template: the full Setup sequence ran cleanly, with the content-only version of this recipe and the 2 guardrail recipes applied separately.
- 3 December 2026, local DDEV, standard-profile Drupal 11.4: this version, guardrails and Editorial workflow included, applied cleanly after a default chat model was set, and failed with the expected message before it was. A second apply changed nothing. The site had 10 articles, 15 image media items with every file present, `test_editor` and `test_editor_2`, both vocabularies, the Editorial workflow, and 14 guardrails in 3 unattached sets.
