BEGIN;
--
-- Create model Attempt
--
CREATE TABLE "books_attempt" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "key" varchar(80) NOT NULL);
--
-- Create model Category
--
CREATE TABLE "books_category" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "fr" varchar(70) NOT NULL UNIQUE, "en" varchar(70) NOT NULL, "ar" varchar(70) NOT NULL, "rank" integer NOT NULL);
--
-- Create model Config
--
CREATE TABLE "books_config" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "keywords" text NOT NULL, "publishing" bool NOT NULL, "announcement" varchar(180) NOT NULL);
--
-- Create model Audit
--
CREATE TABLE "books_audit" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "action" varchar(50) NOT NULL, "target" varchar(150) NOT NULL, "actor_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Listing
--
CREATE TABLE "books_listing" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "title" varchar(150) NOT NULL, "author" varchar(120) NOT NULL, "isbn" varchar(20) NOT NULL, "description" text NOT NULL, "price" decimal NOT NULL, "condition" integer NOT NULL, "state" varchar(12) NOT NULL, "hidden" bool NOT NULL, "cover" integer unsigned NOT NULL CHECK ("cover" >= 0), "category_id" bigint NOT NULL REFERENCES "books_category" ("id") DEFERRABLE INITIALLY DEFERRED, "owner_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Image
--
CREATE TABLE "books_image" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "path" varchar(60) NOT NULL UNIQUE, "listing_id" bigint NOT NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Favorite
--
CREATE TABLE "books_favorite" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "owner_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "listing_id" bigint NOT NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Message
--
CREATE TABLE "books_message" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "body" text NOT NULL, "photo" varchar(60) NOT NULL, "seen" bool NOT NULL, "sender_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Profile
--
CREATE TABLE "books_profile" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "city" varchar(80) NOT NULL, "phone" varchar(30) NOT NULL, "photo" varchar(60) NOT NULL, "verified" bool NOT NULL, "demo" bool NOT NULL, "muted" text NOT NULL CHECK ((JSON_VALID("muted") OR "muted" IS NULL)), "epoch" integer unsigned NOT NULL CHECK ("epoch" >= 0), "owner_id" integer NOT NULL UNIQUE REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Purchase
--
CREATE TABLE "books_purchase" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "state" varchar(12) NOT NULL, "buyer_ok" bool NOT NULL, "seller_ok" bool NOT NULL, "price" decimal NOT NULL, "listing_id" bigint NOT NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Meeting
--
CREATE TABLE "books_meeting" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "place" varchar(180) NOT NULL, "date" datetime NOT NULL, "state" varchar(12) NOT NULL, "proposer_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "purchase_id" bigint NOT NULL REFERENCES "books_purchase" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model History
--
CREATE TABLE "books_history" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "event" varchar(24) NOT NULL, "actor_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "purchase_id" bigint NOT NULL REFERENCES "books_purchase" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Review
--
CREATE TABLE "books_review" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "stars" integer NOT NULL, "body" text NOT NULL, "hidden" bool NOT NULL, "purchase_id" bigint NOT NULL UNIQUE REFERENCES "books_purchase" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Report
--
CREATE TABLE "books_report" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "reason" text NOT NULL, "decision" text NOT NULL, "account_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "listing_id" bigint NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED, "message_id" bigint NULL REFERENCES "books_message" ("id") DEFERRABLE INITIALLY DEFERRED, "reporter_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "review_id" bigint NULL REFERENCES "books_review" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Create model Thread
--
CREATE TABLE "books_thread" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "buyer_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "listing_id" bigint NOT NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Add field thread to purchase
--
CREATE TABLE "new__books_purchase" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "state" varchar(12) NOT NULL, "buyer_ok" bool NOT NULL, "seller_ok" bool NOT NULL, "price" decimal NOT NULL, "listing_id" bigint NOT NULL REFERENCES "books_listing" ("id") DEFERRABLE INITIALLY DEFERRED, "thread_id" bigint NOT NULL REFERENCES "books_thread" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "new__books_purchase" ("id", "created", "state", "buyer_ok", "seller_ok", "price", "listing_id", "thread_id") SELECT "id", "created", "state", "buyer_ok", "seller_ok", "price", "listing_id", NULL FROM "books_purchase";
DROP TABLE "books_purchase";
ALTER TABLE "new__books_purchase" RENAME TO "books_purchase";
CREATE INDEX "books_attempt_created_54c8aed2" ON "books_attempt" ("created");
CREATE INDEX "books_attempt_key_4ebf0afb" ON "books_attempt" ("key");
CREATE INDEX "books_audit_created_a6a020de" ON "books_audit" ("created");
CREATE INDEX "books_audit_actor_id_4e3d3e3d" ON "books_audit" ("actor_id");
CREATE INDEX "books_listing_created_3719cd3b" ON "books_listing" ("created");
CREATE INDEX "books_listing_title_22df8687" ON "books_listing" ("title");
CREATE INDEX "books_listing_isbn_1ab853a8" ON "books_listing" ("isbn");
CREATE INDEX "books_listing_state_6824bc9b" ON "books_listing" ("state");
CREATE INDEX "books_listing_category_id_df5bb881" ON "books_listing" ("category_id");
CREATE INDEX "books_listing_owner_id_fe1f1795" ON "books_listing" ("owner_id");
CREATE INDEX "books_image_listing_id_7013c9f3" ON "books_image" ("listing_id");
CREATE INDEX "books_favorite_created_cd9c1c87" ON "books_favorite" ("created");
CREATE INDEX "books_favorite_owner_id_c2e81ca1" ON "books_favorite" ("owner_id");
CREATE INDEX "books_favorite_listing_id_b6f46933" ON "books_favorite" ("listing_id");
CREATE INDEX "books_message_created_0063c160" ON "books_message" ("created");
CREATE INDEX "books_message_sender_id_84a5aeb8" ON "books_message" ("sender_id");
CREATE INDEX "books_meeting_created_345ded5a" ON "books_meeting" ("created");
CREATE INDEX "books_meeting_proposer_id_10f363f0" ON "books_meeting" ("proposer_id");
CREATE INDEX "books_meeting_purchase_id_92a47ddd" ON "books_meeting" ("purchase_id");
CREATE INDEX "books_history_created_3e18d9aa" ON "books_history" ("created");
CREATE INDEX "books_history_actor_id_25efc7e6" ON "books_history" ("actor_id");
CREATE INDEX "books_history_purchase_id_70f3dd64" ON "books_history" ("purchase_id");
CREATE INDEX "books_review_created_61ad2223" ON "books_review" ("created");
CREATE INDEX "books_report_created_9b28f67e" ON "books_report" ("created");
CREATE INDEX "books_report_account_id_5f6dd0ab" ON "books_report" ("account_id");
CREATE INDEX "books_report_listing_id_136cf6e2" ON "books_report" ("listing_id");
CREATE INDEX "books_report_message_id_7d619d85" ON "books_report" ("message_id");
CREATE INDEX "books_report_reporter_id_223cac01" ON "books_report" ("reporter_id");
CREATE INDEX "books_report_review_id_62040184" ON "books_report" ("review_id");
CREATE INDEX "books_thread_created_0eba84bb" ON "books_thread" ("created");
CREATE INDEX "books_thread_buyer_id_b20fd4ac" ON "books_thread" ("buyer_id");
CREATE INDEX "books_thread_listing_id_084de334" ON "books_thread" ("listing_id");
CREATE INDEX "books_purchase_created_528fd27f" ON "books_purchase" ("created");
CREATE INDEX "books_purchase_listing_id_edff30dc" ON "books_purchase" ("listing_id");
CREATE INDEX "books_purchase_thread_id_7085be9f" ON "books_purchase" ("thread_id");
--
-- Create model Notice
--
CREATE TABLE "books_notice" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "event" varchar(30) NOT NULL, "detail" varchar(200) NOT NULL, "seen" bool NOT NULL, "owner_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "thread_id" bigint NULL REFERENCES "books_thread" ("id") DEFERRABLE INITIALLY DEFERRED);
--
-- Add field thread to message
--
CREATE TABLE "new__books_message" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "body" text NOT NULL, "photo" varchar(60) NOT NULL, "seen" bool NOT NULL, "sender_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "thread_id" bigint NOT NULL REFERENCES "books_thread" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "new__books_message" ("id", "created", "body", "photo", "seen", "sender_id", "thread_id") SELECT "id", "created", "body", "photo", "seen", "sender_id", NULL FROM "books_message";
DROP TABLE "books_message";
ALTER TABLE "new__books_message" RENAME TO "books_message";
CREATE INDEX "books_notice_created_8b2457a1" ON "books_notice" ("created");
CREATE INDEX "books_notice_owner_id_37b33ed8" ON "books_notice" ("owner_id");
CREATE INDEX "books_notice_thread_id_3bd840f2" ON "books_notice" ("thread_id");
CREATE INDEX "books_message_created_0063c160" ON "books_message" ("created");
CREATE INDEX "books_message_sender_id_84a5aeb8" ON "books_message" ("sender_id");
CREATE INDEX "books_message_thread_id_d3ddbdec" ON "books_message" ("thread_id");
--
-- Create constraint valid_book on model listing
--
CREATE TABLE "new__books_listing" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "title" varchar(150) NOT NULL, "author" varchar(120) NOT NULL, "isbn" varchar(20) NOT NULL, "description" text NOT NULL, "price" decimal NOT NULL, "condition" integer NOT NULL, "state" varchar(12) NOT NULL, "hidden" bool NOT NULL, "cover" integer unsigned NOT NULL CHECK ("cover" >= 0), "category_id" bigint NOT NULL REFERENCES "books_category" ("id") DEFERRABLE INITIALLY DEFERRED, "owner_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, CONSTRAINT "valid_book" CHECK (("condition" BETWEEN 0 AND 3 AND "price" > '0')));
INSERT INTO "new__books_listing" ("id", "created", "title", "author", "isbn", "description", "price", "condition", "state", "hidden", "cover", "category_id", "owner_id") SELECT "id", "created", "title", "author", "isbn", "description", "price", "condition", "state", "hidden", "cover", "category_id", "owner_id" FROM "books_listing";
DROP TABLE "books_listing";
ALTER TABLE "new__books_listing" RENAME TO "books_listing";
CREATE INDEX "books_listing_created_3719cd3b" ON "books_listing" ("created");
CREATE INDEX "books_listing_title_22df8687" ON "books_listing" ("title");
CREATE INDEX "books_listing_isbn_1ab853a8" ON "books_listing" ("isbn");
CREATE INDEX "books_listing_state_6824bc9b" ON "books_listing" ("state");
CREATE INDEX "books_listing_category_id_df5bb881" ON "books_listing" ("category_id");
CREATE INDEX "books_listing_owner_id_fe1f1795" ON "books_listing" ("owner_id");
--
-- Alter unique_together for favorite (1 constraint(s))
--
CREATE UNIQUE INDEX "books_favorite_owner_id_listing_id_656d5ae7_uniq" ON "books_favorite" ("owner_id", "listing_id");
--
-- Create constraint stars_range on model review
--
CREATE TABLE "new__books_review" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "created" datetime NOT NULL, "stars" integer NOT NULL, "body" text NOT NULL, "hidden" bool NOT NULL, "purchase_id" bigint NOT NULL UNIQUE REFERENCES "books_purchase" ("id") DEFERRABLE INITIALLY DEFERRED, CONSTRAINT "stars_range" CHECK ("stars" BETWEEN 1 AND 5));
INSERT INTO "new__books_review" ("id", "created", "stars", "body", "hidden", "purchase_id") SELECT "id", "created", "stars", "body", "hidden", "purchase_id" FROM "books_review";
DROP TABLE "books_review";
ALTER TABLE "new__books_review" RENAME TO "books_review";
CREATE INDEX "books_review_created_61ad2223" ON "books_review" ("created");
--
-- Alter unique_together for thread (1 constraint(s))
--
CREATE UNIQUE INDEX "books_thread_listing_id_buyer_id_eed6f454_uniq" ON "books_thread" ("listing_id", "buyer_id");
--
-- Create constraint single_sale on model purchase
--
CREATE UNIQUE INDEX "single_sale" ON "books_purchase" ("listing_id") WHERE "state" IN ('accepted', 'completed');
--
-- Create constraint one_request on model purchase
--
CREATE UNIQUE INDEX "one_request" ON "books_purchase" ("thread_id") WHERE "state" IN ('pending', 'accepted');
COMMIT;
