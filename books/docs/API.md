# HTTP contract

The client uses same-origin, session-authenticated JSON responses. All paths below start with /api/. Call GET init for csrf and cookies. For POST send the token in X-CSRFToken, preserve cookies and refresh init after login or password changes. Use form encoding, multipart for uploads. IDs are positive decimal integers. Timestamps are ISO 8601. Prices are decimal strings. Mutations return an empty object or a resource id. Failures include a localized error key, e.g. unavailable. HTTP 400 means invalid state or data, 403 includes missing authorization or invalid CSRF, 404 missing objects, 409 conflicts, 503 unavailable storage or mail. Framework error pages can be HTML.

| GET | Query and result |
|---|---|
| init, counts | Session profile and unread totals. init adds category labels, favorites and announcement. |
| catalog | q, seller, category, condition 0–3, city, min, max, sort new/old/asc/desc, page starting at 0, mode home/mine/favorites. Returns books and total, 12 per page. Home includes shelves. |
| detail, seller | id. Listing or profile, rating and latest 50 reviews. Detail includes similar books. |
| threads, conversation | Optional q for up to 80 conversations. Conversation id and optional before message id return 60 messages and the associated purchase, history and meetings. |
| notices | Latest 150 events for the session owner. |
| board | Superuser. Optional q for user name and title. Dashboard totals, up to 100 users, listings and reports per view, hidden reviews, settings, 80 audit entries and backup names. |

| POST | Fields and rules |
|---|---|
| register, login | email, password. Registration adds name, city, optional phone and photo. Optional lang fr/en/ar. |
| resend, recover, verify, reset | Email for requesting links. token for verification or reset, plus new password for reset. |
| profile, password, deactivate, logout | name, city, phone, optional photo or clear, repeated mute event keys. Password requires current and password. Deactivation requires current. Logout has no parameters. |
| save | Optional owned id, title, author, isbn, description, category id, condition, price, repeated images and remove filenames. Changes reject pending requests. |
| pause, publish, delete, favorite | Listing id. First three require ownership. Delete is a soft removal. Favorite toggles membership. |
| contact, request | Available listing id. Returns conversation id. request also opens a pending purchase at the displayed price. |
| send, seen, read | Conversation id plus body and/or photo for send, last message id for seen. read accepts a notice id or marks all read. |
| accept, refuse, cancel, confirm | Conversation id and purchase id. Seller decides, buyer cancels while pending, both confirm after acceptance. |
| propose, agree, decline | id, purchase and either place with timezone-aware date, or meeting id to decide another person's pending proposal. A new proposal supersedes pending proposals. |
| review | id, purchase, stars 1–5 and body. Completed buyer only. Reviews are immutable for authors. Moderators may hide and restore them. |
| report | kind listing/account/review/message, target id, reason. Only participants can report messages. |
| hide, restore, remove, suspend, activate, hideReview, restoreReview | Administrator only, matching target id. Reserved listings cannot be removed. |
| resolve, category, drop, settings | Admin. Report id and decision. Category optional id, fr, en, ar and rank. drop requires unused category id. Settings replace keywords, publishing checkbox and announcement. |
| backup | Admin. Creates a snapshot. POST /backup/{filename} with CSRF downloads a known snapshot. |

GET /photos/{filename} serves re-encoded JPEGs referenced by an eligible listing, public profile or participant-only message. Private files are outside the static root. The single-page client uses hash routes such as /#catalog and /#thread/12. Unknown client routes display a translated missing-page view.
