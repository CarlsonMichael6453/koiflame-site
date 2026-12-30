# KoiFlame Studios · website polish (review candidate)

Base: d654823d4a99cb814949ce0acb44a06185104709. Michael approved merging this review source. Keep the existing public preview, production domain, and DNS unchanged until approved for publication.

## Design
- Shorter desktop/mobile opening with original KoiFlame mark, tagline, and current Azhurel gameplay imagery; warm ember edges instead of bright continuous flame border.
- Game-first showcase: Azhurel featured, app screenshots framed like phones; legend follows the showcase. Existing screenshot gallery rebuilt only through styling, not replaced. Easy Read and system reduced motion are retained. Scroll reveal no longer makes whole sections invisible while scrolling.
- Dedicated `azhurel.html`, `apron-pocket.html`, `diary.html` with actual current screenshots, planned platforms, support, and website privacy link. No release dates, download badges, or features invented.
- Web design remains separate. Real self-owned studio example, clearly labeled. The proposed $150 social tier is **40 posts total per month across up to three profiles**; confirm with Michael before publication. Keeping $100/20 posts and all quoted website/hosting/bundle prices pending owner review.

## Trailer handoff
Michael approved adding both new product demos to the respective home, catalog and product detail slots and merging the source. Apron Pocket is the supplied original; Lullavelle retains the original supplied diary audio and footage with the renamed closing title. The existing full Azhurel trailer remains intact. The shorter Azhurel teaser is not part of this change. Read `games/trailer-manifest.json` for provenance; working brand and music rights still need final clearance before the public launch.

All dialogs lazy-assign MP4 URL on the click, use native controls, and preserve direct links and the actual opener on close. Confirm on a physical iPhone and Android before release.

## Before public release
- Preview has `noindex, nofollow` on all pages and `data-kf-services="pending"`. This deliberately hides the unverified FormSubmit and MailerLite controls and stops automatic loading. Direct mail links remain. Once domain email forwarding, FormSubmit delivery, MailerLite domain authentication + opt-in and unsubscribe are verified, enable each integration only as appropriate and update actual privacy disclosure. Do not set the ready flag before verifying **both** forms. Tests do not submit any message or signup.
- Website-only privacy is a review draft and labels actual preview practices. Prior broad draft is preserved in `PRIVACY-ORIGINAL-DRAFT.html.txt` for review, **exclude this and other internal docs from production deployment**. Existing terms/EULA/delete pages are explicitly drafts, not effective agreements. Confirm a named data controller/processors, current retention and rights workflow and review with counsel before public release; product-specific privacy and deletion paths need final app data inventory. Never infer that a personal address or generic privacy notice satisfies store requirements.
- Once the actual domain is verified and approved for deployment: set up custom domain HTTPS, set canonical tags and absolute OG image URLs, finalize sitemap from `sitemap-review.xml`, remove noindex from public approved pages only, exclude draft/legal planning files and unpublished product claims; retain MX/TXT records when changing web DNS. Avoid removing the existing preview or redirecting until the new URL works signed out and on real phones. No DNS/Pages setting touched in this candidate.
- Apple: organization website functional public and associated with entity, domain work email, legal name, D-U-N-S, binding authority. https://developer.apple.com/programs/enroll/
- Google: verify organization via legal records / payments profile, verified contacts, website ownership in Search Console. https://support.google.com/googleplay/android-developer/answer/13628312?hl=en and https://support.google.com/webmasters/answer/9008080?hl=en
- Before app listing: exact app privacy disclosures, age rating and store support URLs. Keep unfinished app policies clearly labeled.

## Verification
`python tests/review_check.py`: 11 HTML pages, 455 local references, unique IDs, one main/H1/body, all img alt attributes, valid trailer dialog links, noindex/pending services.
`node tests/trailer_focus.test.mjs`: shared trailer dialog opens from both homepage triggers, pauses and rewinds, restores actual opener, modified clicks keep normal behavior, singular close listener.
`node --check script.js` and `node --check flame.js` pass.
Rendered browser QA of these changes not yet verified: local Chromium binary absent, prior install denied, and cloud browser cannot reach task-local HTTP server. Existing published preview tested before changes. Must render exact candidate at desktop and 320/390/430px phone widths, check easy read/reduced motion, tab navigation, trailer/gallery, no page scroll overflow, real iPhone and Android. Do not deploy to production until those checks pass.
