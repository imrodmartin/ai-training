# DrupalHelps AI course starter recipe

Sample content for *A Hands-On Introduction to Drupal AI*. Students apply it in Module 0, right after `drush en`.

All of it is about Riverside Public Library, a made-up library. The manual uses the same example.

## What it adds

- **Article content type** with Body and Image fields. Drupal CMS has no Article type out of the box, and the labs use Article everywhere.
- **Basic HTML text format** with CKEditor 5. The article bodies use it, so in Lab 3a students add the AI Tools button to Basic HTML.
- **Topics vocabulary**, left empty. The taxonomy steward agent fills it in Lab 5.
- **Tags vocabulary**, which Lab 5 uses to test that the agent stays out of it.
- **10 articles**, each written with a lab in mind:

  | # | Article | Used in |
  |---|---|---|
  | 1 | Summer Reading Challenge opens June 7 | Tone (3a), SEO (9) |
  | 2 | Library card eligibility and renewal | Plain language (4). Written dense on purpose |
  | 3 | No more overdue fines starting January 1 | SEO (9), tags (9C) |
  | 4 | Meeting room reservation policy | Plain language (4). Written dense on purpose |
  | 5 | Free tax help at the Main Branch | PII guardrail (2). Names a staff contact with email and phone |
  | 6 | Borrow e-books and audiobooks with your library card | Near-duplicate topics (5) |
  | 7 | Digital library: downloading books to your device | Near-duplicate topics (5) |
  | 8 | Homework help for students in grades 3 to 12 | Tags (9C) |
  | 9 | Library Board approves 2027 budget | "Keep every fact" checks. Full of numbers |
  | 10 | Eastside Branch renovation: what to expect | Tone (3a), SEO (9) |

- **15 images in the media library**, 3 for each row of Lab 9B's tally table. Alt text is left empty on purpose so the bulk alt text tool has work to do.
  - Photos of people: 3 photos
  - Charts and infographics: visits chart, budget chart, summer reading infographic
  - Logos and icons: library logo, Wi-Fi icon, a purely decorative leaf border
  - Buildings and places: 2 photos and a branch map
  - Screenshots: catalog search, digital loans, room booking
- **2 test editors**, `test_editor` and `test_editor_2`, with the Content editor role. They have no passwords. Log in with `drush uli --name=test_editor`. Lab 9E sets AI Metering quotas on both.

Applying the recipe twice is safe. Content that already exists is skipped.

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

The tax-help photo shows 2 people in military uniform, so the model will likely call them service members. That's useful in Lab 3b: the AI draft is accurate but wrong for the library page, and a person has to fix it.

To swap a photo, replace the file in `images/` with a JPEG of the same name and run `python3 tools/build.py`. Use only photos you own or that are licensed for reuse.

## Change the content

Edit `tools/content.py`, then run `python3 tools/build.py`. Don't edit `content/` by hand: the build replaces it.

To redraw the charts, logo, map, and screenshots, run `python3 tools/draw_images.py`. It needs Pillow and matplotlib.

## Get it to students

Students need the recipe folder inside their Drupal Forge project, at `recipes/drupalhelps_ai_starter`. The simplest route is a public Git repository that holds only this folder, with `recipe.yml` at the top.

Then the command for the class chat is:

```bash
git clone --depth 1 https://github.com/YOUR-ACCOUNT/drupalhelps_ai_starter.git recipes/drupalhelps_ai_starter && vendor/bin/drush recipe "$PWD/recipes/drupalhelps_ai_starter" && vendor/bin/drush cr
```

Run it from the project root. Keep `"$PWD/..."`: Drush reads a relative recipe path from the web root, not from where you are, so `recipes/drupalhelps_ai_starter` on its own fails with "is not a directory".

Replace `YOUR-ACCOUNT` with the real account before class, and test the command on a fresh Drupal Forge site.

The `tools/` and `images/` folders aren't needed on student sites. The build copies the images into `content/file/`.

## Tested

Tested on 3 December 2026 against a fresh Drupal CMS install (Drupal 11.4.14) in DDEV, without the AI modules. It applied cleanly, and a second apply changed nothing. The site had:

- 10 articles, rendering as HTML
- all 15 image media items, with every file present
- `test_editor` with the Content editor role
- both vocabularies

It hasn't been tested on Drupal Forge's Drupal CMS template.
