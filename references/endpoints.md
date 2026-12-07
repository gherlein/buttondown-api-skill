# Buttondown API endpoints

Generated 2026-12-07 from https://docs.buttondown.com/openapi.json by scripts/gen_reference.py. Do not edit by hand.

Base URL `https://api.buttondown.com/v1`. Auth header `Authorization: Token $BUTTONDOWN_API_KEY`.
`*` marks a required body field. Every endpoint can also return 401 (no/bad key) and 429 (rate limited);
those are left out below. Field details: references/schemas.md.

## accounts

### `GET /accounts/me`: Get Account
Retrieve the account associated with the current API key
- Returns: 200 `Account`; errors 409

## advertising_units

### `GET /advertising_units`: List Advertising Units
List all advertising units
- Query: `page`
- Returns: 200 `AdvertisingUnitPage`; errors 400, 403, 409

### `POST /advertising_units`: Create Advertising Unit
Create a new advertising unit
- Body `AdvertisingUnitInput` (application/json): `title`*, `description`, `behavior`, `url`, `price`, `allows_html`, `allows_image`, `max_characters`, `submission_deadline_days`
- Returns: 201 `AdvertisingUnit`; errors 400, 403, 409

### `GET /advertising_units/slots`: List Advertising Slots
List all advertising slots
- Query: `page`
- Returns: 200 `AdvertisingSlotPage`; errors 400, 403, 409

### `PATCH /advertising_units/slots/{id}`: Update Advertising Slot
Update an advertising slot's sponsor content
- Body `AdvertisingSlotUpdateInput` (application/json): `content`, `content_approved_at`, `content_image_id`, `content_rejection_reason`, `content_url`, `sponsor_company`, `sponsor_email`, `sponsor_name`, `status`
- Returns: 200 `AdvertisingSlot`; errors 400, 404, 409

### `PATCH /advertising_units/{id}`: Update Advertising Unit
Update an advertising unit's properties
- Body `AdvertisingUnitUpdateInput` (application/json): `title`, `description`, `dates`, `behavior`, `url`, `price`, `allows_html`, `allows_image`, `max_characters`, `submission_deadline_days`
- Returns: 200 `AdvertisingUnit`; errors 400, 404, 409

### `DELETE /advertising_units/{id}`: Delete Advertising Unit
Delete an advertising unit
- Returns: 204; errors 400, 404, 409

## api_requests

### `GET /api_requests`: List Api Requests
List all API requests
- Query: `api_key_id`, `creation_date__gt`, `creation_date__lt`, `cursor`, `date__end`, `date__start`, `limit`, `method`, `path`, `source`, `status_code`, `version`
- Returns: 200 `APIRequestList`; errors 400, 403, 409

### `GET /api_requests/{id}`: Retrieve Api Request
Retrieve a specific API request by its ID
- Returns: 200 `APIRequestDetail`; errors 403, 404, 409

## attachments

### `GET /attachments`: List Attachments
List all attachments
- Query: `ids`, `page_size`, `page`
- Returns: 200 `AttachmentPage`; errors 403, 422

### `POST /attachments`: Create Attachment
Upload a new attachment
- Body (multipart/form-data): `file`, `name`
- Returns: 201 `Attachment`; errors 403, 409, 422

### `GET /attachments/{id}`: Retrieve Attachment
Retrieve an attachment
- Returns: 200 `Attachment`; errors 403, 404

### `DELETE /attachments/{id}`: Delete Attachment
Delete an attachment
- Returns: 204; errors 403, 404, 409

## automations

### `GET /automations`: List Automations
List all automations
- Query: `page`
- Returns: 200 `AutomationPage`; errors 400, 403, 409

### `POST /automations`: Create Automation
Create a new automation
- Body `AutomationInput` (application/json): `name`*, `trigger`*, `actions`*, `filters`, `metadata`, `should_evaluate_filter_after_delay`
- Returns: 201 `Automation`; errors 400, 403, 409, 422

### `GET /automations/{id}`: Retrieve Automation
Retrieve a specific automation by its ID
- Returns: 200 `Automation`; errors 403, 404, 409

### `PATCH /automations/{id}`: Update Automation
Update an automation's properties
- Body `AutomationUpdateInput` (application/json): `name`, `status`, `trigger`, `timing`, `actions`, `filters`, `metadata`, `should_evaluate_filter_after_delay`
- Returns: 200 `Automation`; errors 400, 403, 404, 409, 422

### `DELETE /automations/{id}`: Delete Automation
Delete an automation
- Returns: 204; errors 403, 404, 409

### `GET /automations/{id}/analytics`: Retrieve Automation Analytics
Retrieve analytics data for an automation
- Returns: 200 `Analytics`; errors 403, 404, 409

### `POST /automations/{id}/invoke`: Invoke Automation
Manually trigger an automation
- Returns: 200; errors 400, 403, 404, 409

### `POST /automations/{id}/send-draft`: Send Automation Draft
Send a draft of an automation's custom email to specific recipients
- Body `AutomationSendDraftInput` (application/json): `subject`*, `body`*, `template`, `attachment_ids`, `recipients`
- Returns: 200; errors 400, 403, 404, 409, 422

## books

### `GET /books`: List Books
List all books for the authenticated newsletter
- Query: `page`
- Returns: 200 `BookPage`; errors 403, 409

### `POST /books`: Create Book
Create a new book
- Body `BookInput` (application/json): `title`*, `url`, `image_url`, `description`, `year`, `isbn`, `shared`
- Returns: 201 `Book`; errors 400, 403, 409, 422

### `GET /books/{id}`: Retrieve Book
Retrieve a specific book by its ID
- Returns: 200 `Book`; errors 403, 404, 409

### `PATCH /books/{id}`: Update Book
Update a book's properties
- Body `BookUpdateInput` (application/json): `title`, `url`, `image_url`, `description`, `year`, `isbn`, `shared`
- Returns: 200 `Book`; errors 400, 403, 404, 409, 422

### `DELETE /books/{id}`: Delete Book
Delete a book
- Returns: 204; errors 403, 404, 409

## bulk_actions

### `POST /bulk_actions`: Create Bulk Action
Create a new bulk action
- Body `BulkActionInput` (application/json): `type`*, `metadata`*
- Returns: 201 `BulkAction`; errors 400, 403, 409

### `GET /bulk_actions/{id}`: Retrieve Bulk Action
Retrieve the status of a bulk action
- Returns: 200 `BulkAction`; errors 403, 404, 409

## comments

### `GET /comments`: List Comments
List all comments
- Query: `date__end`, `date__start`, `email_id`, `expand`, `ordering`, `parent_id`, `status`, `subscriber_id`, `page`
- Returns: 200 `CommentPage`; errors 400, 403, 409, 422

### `POST /comments`: Create Comment
Create a new comment or reply to an existing comment. If subscriber_id is provided, the comment is attributed to that subscriber; otherwise it is attributed to the newsletter author.
- Body `CommentInput` (application/json): `text`*, `parent_id`, `email_id`, `subscriber_id`
- Returns: 201 `Comment`; errors 400, 403, 404, 409, 422

### `GET /comments/{id}`: Retrieve Comment
Retrieve a specific comment by its ID
- Returns: 200 `Comment`; errors 403, 404, 409

### `PATCH /comments/{id}`: Update Comment
Update a comment's status. Only the newsletter owner can call this.
- Body `CommentUpdateInput` (application/json): `status`*
- Returns: 200 `Comment`; errors 400, 403, 404, 422

### `DELETE /comments/{id}`: Delete Comment
Delete a comment. Only the comment owner (subscriber) or the newsletter author can delete a comment.
- Returns: 204; errors 403, 404, 422

## coupons

### `GET /coupons`: List Coupons
List all Stripe coupons
- Query: `page`
- Returns: 200 `StripeCouponPage`; errors 400, 403, 409

## emails

### `GET /emails`: List Emails
List all emails
- Query: `status`, `-status`, `ids`, `ordering`, `creation_date__start`, `creation_date__end`, `publish_date__start`, `publish_date__end`, `excluded_fields`, `source`, `archival_mode`, `email_type`, `subject`, `image_id`, `attachments`, `snippet_id`, `deliveries__start`, `deliveries__end`, `click_rate__start`, `click_rate__end`, `open_rate__start`, `open_rate__end`, `page`
- Returns: 200 `EmailPage`; errors 400, 403, 404, 409, 422

### `POST /emails`: Create Email
Create a new email
- Body `EmailInput` (application/json): `attachments`, `publish_date`, `subject`*, `slug`, `description`, `canonical_url`, `image`, `body`, `archival_mode`, `email_type`, `status`, `metadata`, `secondary_id`, `filters`, `template`, `commenting_mode`, `related_email_ids`, `featured`, `should_trigger_pay_per_email_billing`
- Returns: 201 `Email`; errors 400, 403, 409, 422

### `GET /emails/{id}`: Retrieve Email
Retrieve a specific email by its ID
- Returns: 200 `Email`; errors 403, 404, 409, 422

### `PATCH /emails/{id}`: Update Email
Update an email's properties
- Body `EmailUpdateInput` (application/json): `attachments`, `publish_date`, `subject`, `description`, `canonical_url`, `body`, `archival_mode`, `email_type`, `status`, `metadata`, `image`, `slug`, `secondary_id`, `filters`, `template`, `commenting_mode`, `related_email_ids`, `featured`, `should_trigger_pay_per_email_billing`
- Returns: 200 `Email`; errors 400, 403, 404, 409, 422

### `DELETE /emails/{id}`: Delete Email
Delete an email
- Returns: 204; errors 403, 404, 409, 422

### `GET /emails/{id}/analytics`: Retrieve Email Analytics
Retrieve analytics for a specific email
- Returns: 200 `Analytics`; errors 403, 404, 409, 422

### `GET /emails/{id}/history`: Retrieve Email History
Retrieve the edit history for a specific email
- Query: `expand`, `field`, `page`, `ordering`, `query`, `page_size`
- Returns: 200 `HistoryPage`; errors 400, 403, 404, 409, 422

### `GET /emails/{id}/history/body/{history_id}`: Retrieve Email History By Id
Retrieve a specific historical version of an email's body
- Query: `expand`
- Returns: 200 `History`; errors 403, 404, 409, 422

### `POST /emails/{id}/publish`: Publish Email
Publish an email
- Body `EmailUpdateInput` (application/json): `attachments`, `publish_date`, `subject`, `description`, `canonical_url`, `body`, `archival_mode`, `email_type`, `status`, `metadata`, `image`, `slug`, `secondary_id`, `filters`, `template`, `commenting_mode`, `related_email_ids`, `featured`, `should_trigger_pay_per_email_billing`
- Returns: 200 `Email`; errors 400, 403, 404, 409, 422

### `GET /emails/{id}/renders`: Retrieve Email Renders
Retrieve rendered HTML for a specific email
- Query: `target`
- Returns: 200 `Render`; errors 400, 403, 404, 409, 422

### `POST /emails/{id}/send-draft`: Send Draft
Send a draft email to specific recipients
- Body `SendDraftInput` (application/json): `subscribers`, `recipients`
- Returns: 200; errors 400, 403, 404, 409, 422

## events

### `GET /events`: List Events
List all events
- Query: `event_type`, `ordering`, `expand`, `email_id`, `automation_id`, `subscriber_id`, `cursor`, `page_size`, `page`
- Returns: 200 `EmailEventPage`; errors 400, 403, 409

### `GET /events/{id}`: Get Event
Retrieve a specific event by its ID
- Query: `expand`
- Returns: 200 `EmailEvent`; errors 403, 404

## exports

### `GET /exports`: List Exports
List all exports
- Query: `page`
- Returns: 200 `ExportPage`; errors 400, 403, 409

### `POST /exports`: Create Export
Create a new data export
- Body `ExportInput` (application/json): `collections`*, `parameters`, `format`, `columns`
- Returns: 201 `Export`; errors 400, 403, 409, 422

### `GET /exports/{id}`: Retrieve Export
Retrieve a specific export by its ID
- Returns: 200 `Export`; errors 403, 404, 409

## external_feeds

### `GET /external_feeds`: List External Feed
List all external feeds
- Query: `page`
- Returns: 200 `ExternalFeedPage`; errors 403, 409

### `POST /external_feeds`: Create External Feed
Create a new external feed
- Body `ExternalFeedInput` (application/json): `url`*, `behavior`*, `cadence`*, `cadence_metadata`, `filters`*, `subject`*, `body`*, `label`, `metadata`, `skip_old_items`
- Returns: 201 `ExternalFeed`; errors 400, 403, 409, 422

### `GET /external_feeds/{id}`: Retrieve External Feed
Retrieve a specific external feed by its ID
- Returns: 200 `ExternalFeed`; errors 403, 404, 409

### `PATCH /external_feeds/{id}`: Update External Feed
Update an external feed's properties
- Body `ExternalFeedUpdateInput` (application/json): `behavior`, `cadence`, `cadence_metadata`, `filters`, `subject`, `body`, `label`, `status`, `metadata`, `skip_old_items`
- Returns: 200 `ExternalFeed`; errors 400, 403, 404, 409, 422

### `DELETE /external_feeds/{id}`: Delete External Feed
Delete an external feed
- Returns: 204; errors 403, 404, 409

### `GET /external_feeds/{id}/items`: Retrieve Items
Retrieve items from an external feed
- Query: `expand`, `page`
- Returns: 200 `ExternalFeedItemPage`; errors 400, 403, 404, 409, 422

### `POST /external_feeds/{id}/items`: Poll Items
Poll for new items in an external feed
- Returns: 200 `Empty`; errors 403, 404, 409

## forms

### `GET /forms`: List Forms
List all forms
- Query: `status`, `-status`, `admin`, `ordering`, `page`
- Returns: 200 `FormPage`; errors 403, 409

### `POST /forms`: Create Form
Create a new form
- Body `FormInput` (application/json): `title`*, `slug`*, `body`, `css`, `success_body`, `surveys`, `tags`, `admin`, `status`
- Returns: 201 `Form`; errors 400, 403, 409

### `GET /forms/{id}`: Retrieve Form
Retrieve a specific form by its ID
- Returns: 200 `Form`; errors 403, 404, 409

### `PATCH /forms/{id}`: Update Form
Update a form's properties
- Body `FormUpdateInput` (application/json): `title`, `slug`, `body`, `css`, `success_body`, `surveys`, `tags`, `admin`, `status`
- Returns: 200 `Form`; errors 400, 404, 409

### `DELETE /forms/{id}`: Delete Form
Delete a form
- Returns: 204; errors 403, 404, 409

## images

### `GET /images`: List Images
List all uploaded images
- Query: `ids`, `page`, `page_size`
- Returns: 200 `ImagePage`; errors 403, 422

### `POST /images`: Create Image
Upload an image
- Body (multipart/form-data): `image`, `metadata`
- Returns: 201 `Image`; errors 400, 403, 409, 422

### `PATCH /images/{id}`: Update Image
Update an image's metadata
- Body `ImageUpdateInput` (application/json): `metadata`
- Returns: 200 `Image`; errors 400, 404, 409, 422

### `DELETE /images/{id}`: Delete Image
Delete an uploaded image
- Returns: 204; errors 403, 404, 409, 422

## imports

### `GET /imports`: List Imports
List all imports
- Query: `ordering`, `page`
- Returns: 200 `ImportPage`; errors 400, 403, 409

### `POST /imports`: Create Import
Create an import. Upload a CSV of subscribers to create a subscriber import. Upload an export from another platform, or set `source` and the details its API needs in `metadata`, to create an archive import. Archive imports start right away and also import the source's lists of subscribers, tagged with the name of the list they came from. If an identical one already exists, it is returned (with a 2
- Body (multipart/form-data): `file`, `metadata`, `source`
- Returns: 201 `Import`, 200 `Import`; errors 400, 403

### `GET /imports/{id}`: Retrieve Import
Retrieve a specific import by its ID
- Returns: 200 `Import`; errors 403, 404

### `PATCH /imports/{id}`: Update Import
Update an import's properties
- Body `UpdateImportInput` (application/json): `label`, `metadata`, `source`, `status`
- Returns: 200 `Import`; errors 400, 403, 404, 422, 409

### `DELETE /imports/{id}`: Delete Import
Delete an import
- Returns: 204; errors 403, 404

## newsletters

### `GET /newsletters`: List Newsletters
List all newsletters
- Query: `page`
- Returns: 200 `NewsletterPage`; errors 400, 403, 409

### `POST /newsletters`: Create Newsletter
Create a new newsletter. Send `Authorization: Unclaimed` instead of an API key to create an unclaimed newsletter that nobody owns yet: the response's `api_key` can do everything except send email. Unclaimed newsletters are deleted seven days after they are created.
- Body `NewsletterInput` (application/json): `announcement_bar_background_color`, `announcement_bar_text`, `announcement_bar_visibility`, `archive_theme`, `archive_visibility`, `auditing_mode`, `css`, `custom_email_template`, `description`*, `domain`, `email_address`, `email_domain`, `enabled_features`, `footer`, `from_name`, `header`, `icon`, `icon_alt_text`, `image`, `locale`, `metadata`, `name`*, `reply_to_address`, `socials`, `subscription_confirmation_redirect_url`, `subscription_redirect_url`, `template`, `test_mode`, `theme_configuration`, `timezone`, `tint_color`, `username`*, `web_css`
- Returns: 201 `Newsletter`; errors 400, 403, 409, 422

### `GET /newsletters/{id}`: Retrieve Newsletter
Retrieve a specific newsletter by its ID
- Returns: 200 `Newsletter`; errors 403, 404, 409

### `PATCH /newsletters/{id}`: Update Newsletter
Update a newsletter's settings
- Body `NewsletterUpdateInput` (application/json): `announcement_bar_background_color`, `announcement_bar_text`, `announcement_bar_visibility`, `archive_theme`, `archive_visibility`, `auditing_mode`, `css`, `custom_churn_email_body`, `custom_churn_email_subject`, `custom_churn_email_template`, `custom_email_template`, `custom_expired_trial_notification_body`, `custom_expired_trial_notification_subject`, `custom_gift_subscription_email_body`, `custom_gift_subscription_email_subject`, `custom_gift_unsubscription_email_body`, `custom_gift_unsubscription_email_subject`, `custom_gift_unsubscription_email_template`, `custom_premium_confirmation_email_body`, `custom_premium_confirmation_email_subject`, `custom_premium_confirmation_email_template`, `custom_subscription_confirmation_email_subject`, `custom_subscription_confirmation_email_text`, `custom_subscription_confirmation_email_template`, `custom_subscription_confirmation_reminder_email_subject`, `custom_subscription_confirmation_reminder_email_text`, `custom_subscription_confirmed_email_subject`, `custom_subscription_confirmed_email_template`, `custom_subscription_confirmed_email_text`, `description`, `domain`, `email_address`, `email_domain`, `enabled_features`, `footer`, `from_name`, `header`, `icon`, `icon_alt_text`, `image`, `locale`, `metadata`, `name`, `reply_to_address`, `socials`, `subscription_confirmation_redirect_url`, `subscription_redirect_url`, `template`, `test_mode`, `theme_configuration`, `timezone`, `tint_color`, `username`, `web_css`
- Returns: 200 `Newsletter`; errors 400, 403, 404, 409, 422

### `DELETE /newsletters/{id}`: Delete Newsletter
Delete a newsletter
- Returns: 204; errors 403, 404, 409

### `GET /newsletters/{id}/hosting-domain`: Retrieve Hosting Domain
Retrieve the DNS verification status for a newsletter's custom hosting domain. This synchronously re-verifies the domain's DNS records.
- Returns: 200 `HostingDomainRecord`; errors 403, 404, 409

### `GET /newsletters/{id}/sending-domain`: Retrieve Sending Domain
Retrieve the DNS verification status and required records for a newsletter's custom sending domain. While `is_checking` is true, a background re-verification is in flight; poll until it flips to false. Pass `force=true` to trigger a re-check.
- Query: `force`
- Returns: 200 `SendingDomainRecord`; errors 400, 403, 404, 409

## notes

### `GET /notes`: List Notes
List all notes
- Query: `model_type`, `model_id`, `expand`, `page`
- Returns: 200 `NotePage`; errors 400, 403, 409, 422

### `POST /notes`: Create Note Endpoint
Create a new note
- Body `NoteInput` (application/json): `body`*, `model_type`*, `model_id`*, `metadata`
- Returns: 201 `Note`; errors 400, 403, 422, 409

### `DELETE /notes/{id}`: Delete Note Endpoint
Delete a note
- Returns: 204; errors 403, 404, 409

## ping

### `GET /ping`: Ping
Check if the API is reachable and your credentials are valid
- Returns: 200 `Empty`; errors 409

## prices

### `GET /prices`: List Prices
List all prices
- Query: `expand`, `page`
- Returns: 200 `PricePage`; errors 400, 403, 409

### `POST /prices`: Create Price
Create a new price
- Body `PriceInput` (application/json): `amount`, `cadence`*, `currency`*, `description`, `maximum_amount`, `minimum_amount`, `product_id`, `style`*, `suggested_amount`
- Returns: 201 `Price`; errors 400, 403, 409

### `DELETE /prices/{price_id}`: Delete Price
Archive a price, making it unavailable for new subscriptions. Stripe prices cannot be deleted outright; archiving deactivates the price while leaving existing subscriptions on it untouched.
- Returns: 204; errors 400, 403, 404, 409

## public

### `GET /public/emails/{username}`: Search public emails
Search and list public emails for a newsletter. No authentication required.
- Query: `q`, `page`
- Returns: 200 `PublicEmailPage`; errors 404

## segments

### `GET /segments`: List Segments
List all segments
- Query: `page`
- Returns: 200 `SegmentPage`; errors 403, 422

### `POST /segments`: Create Segment
Create a new segment
- Body `SegmentInput` (application/json): `name`*, `description`, `filters`*
- Returns: 201 `Segment`; errors 400, 403, 422

### `GET /segments/{id}`: Retrieve Segment
Retrieve a specific segment by its ID
- Returns: 200 `Segment`; errors 403, 404

### `PATCH /segments/{id}`: Update Segment
Update a segment's properties
- Body `SegmentUpdateInput` (application/json): `name`, `description`, `filters`
- Returns: 200 `Segment`; errors 400, 403, 404, 422

### `DELETE /segments/{id}`: Delete Segment
Delete a segment
- Returns: 204; errors 403, 404

## snippets

### `GET /snippets`: List Snippets
List all snippets
- Query: `page`
- Returns: 200 `SnippetPage`; errors 403, 409, 422

### `POST /snippets`: Create Snippet
Create a new snippet
- Body `SnippetInput` (application/json): `identifier`*, `name`*, `content`, `mode`
- Returns: 201 `Snippet`; errors 400, 403, 409, 422

### `GET /snippets/{id}`: Retrieve Snippet
Retrieve a single snippet.
- Returns: 200 `Snippet`; errors 400, 403, 404, 409

### `PATCH /snippets/{id}`: Update Snippet
Update a snippet.
- Body `SnippetUpdateInput` (application/json): `identifier`, `name`, `content`, `mode`
- Returns: 200 `Snippet`; errors 400, 403, 404, 409, 422

### `DELETE /snippets/{id}`: Delete Snippet
Delete a snippet.
- Returns: 204; errors 403, 404, 409

## subscribers

### `GET /subscribers`: List Subscribers
List all subscribers
- Query: `bounce_date__end`, `bounce_date__start`, `bounce_reason`, `churn_date__end`, `churn_date__start`, `country`, `coupon`, `current_price`, `date__end`, `date__start`, `domain`, `email_address`, `expand`, `form`, `ids`, `ip_address`, `last_click_date__end`, `last_click_date__start`, `last_open_date__end`, `last_open_date__start`, `last_reply_date__end`, `last_reply_date__start`, `-domain`, `-tag`, `-type`, `ordering`, `price`, `referral_code`, `referrer_url`, `open_rate__end`, `open_rate__start`, `click_rate__end`, `click_rate__start`, `risk_score__end`, `risk_score__start`, `segment`, `source`, `subscriber_import`, `tag`, `type`, `undeliverability_date__end`, `undeliverability_date__start`, `undeliverability_reason`, `unsubscription_date__end`, `unsubscription_date__start`, `unsubscription_reason`, `upgrade_date__end`, `upgrade_date__start`, `utm_campaign`, `utm_medium`, `utm_source`, `page`
- Returns: 200 `SubscriberPage`; errors 400, 403, 404, 422, 409

### `POST /subscribers`: Create Subscriber
Create a new subscriber
- Headers: `X-Buttondown-Collision-Behavior`, `X-Buttondown-Bypass-Firewall`
- Body `SubscriberInput` (application/json): `email_address`*, `notes`, `metadata`, `tags`, `referrer_url`, `utm_campaign`, `utm_medium`, `utm_source`, `referring_subscriber_id`, `type`, `ip_address`
- Returns: 201 `Subscriber`; errors 400, 403, 409, 422

### `GET /subscribers/{id_or_email}`: Retrieve Subscriber
Retrieve a specific subscriber by their ID or email address
- Query: `expand`
- Returns: 200 `Subscriber`; errors 403, 404, 409

### `PATCH /subscribers/{id_or_email}`: Update Subscriber
Update a subscriber's properties
- Body `SubscriberUpdateInput` (application/json): `commenting_disabled`, `email_address`, `notes`, `metadata`, `tags`, `referrer_url`, `type`, `unsubscription_reason`, `email_which_prompted_unsubscription_id`
- Returns: 200 `Subscriber`; errors 400, 403, 404, 409, 422

### `DELETE /subscribers/{id_or_email}`: Delete Subscriber
Delete a subscriber
- Returns: 204; errors 403, 404, 409

### `GET /subscribers/{id_or_email}/automations`: Get Automations
List automation attempts for a specific subscriber
- Query: `page`
- Returns: 200 `AutomationForSubscriberPage`; errors 403, 404, 409

### `PATCH /subscribers/{id_or_email}/automations/{automation_attempt_id}`: Update Automation Attempt
Update the status of an automation attempt for a subscriber
- Body `AutomationAttemptUpdateInput` (application/json): `status`*
- Returns: 200 `AutomationForSubscriber`; errors 400, 403, 404, 409

### `POST /subscribers/{id_or_email}/emails/{email_id}`: Send Email To
Send a specific email to a specific subscriber
- Returns: 200 `Empty`; errors 400, 403, 404, 409

### `GET /subscribers/{id_or_email}/referrals`: Get Referrals
List subscribers referred by a specific subscriber
- Query: `page`
- Returns: 200 `SubscriberPage`; errors 403, 404, 409

### `POST /subscribers/{id_or_email}/send-magic-link`: Send Magic Link To Subscriber
Send a magic link email to a subscriber
- Returns: 200; errors 403, 404, 409

### `POST /subscribers/{id_or_email}/send-reminder`: Send Reminder
Send a confirmation reminder email to an unactivated subscriber
- Returns: 200; errors 403, 404, 409

### `GET /subscribers/{id_or_email}/stripe-subscriptions`: Get Stripe Subscriptions
List Stripe subscriptions for a specific subscriber
- Query: `page`
- Returns: 200 `StripeSubscriptionPage`; errors 403, 404, 409

## survey_responses

### `GET /survey_responses`: Retrieve Survey Responses
List all survey responses
- Query: `ordering`, `email_id`, `automation_id`, `subscriber_id`, `source`, `survey_id`, `creation_date__start`, `creation_date__end`, `expand`, `page`
- Returns: 200 `ResponsePage`; errors 403, 409, 422

### `POST /survey_responses`: Create Survey Response
Create a new survey response
- Body `ResponseInput` (application/json): `subscriber_id`*, `survey_id`*, `email_id`*, `answer`*
- Returns: 201 `Response`; errors 400, 403, 404, 409, 422

### `PATCH /survey_responses/{id}`: Update Survey Response
Update a survey response's text. Only the response owner (subscriber) can update their response.
- Body `ResponseUpdateInput` (application/json): `text`
- Returns: 200 `Response`; errors 400, 403, 404, 422

## surveys

### `GET /surveys`: List Surveys
List all surveys
- Query: `status`, `-status`, `ordering`, `page`
- Returns: 200 `SurveyPage`; errors 400, 403, 409, 422

### `POST /surveys`: Create Survey
Create a new survey
- Body `SurveyInput` (application/json): `identifier`*, `question`*, `answers`*, `notes`, `response_cadence`, `is_freeform_response_enabled`, `input_type`, `randomize_answers`
- Returns: 201 `Survey`; errors 400, 403, 409, 422

### `GET /surveys/{id}`: Retrieve Survey
Retrieve a specific survey by its ID
- Returns: 200 `Survey`; errors 400, 403, 404, 409

### `PATCH /surveys/{id}`: Update Survey
Update a survey's properties
- Body `SurveyUpdateInput` (application/json): `notes`, `answers`, `response_cadence`, `status`, `is_freeform_response_enabled`, `input_type`, `randomize_answers`
- Returns: 200 `Survey`; errors 400, 404, 409, 422

### `DELETE /surveys/{id}`: Delete Survey
Delete a survey
- Returns: 204; errors 400, 403, 404, 409

## tags

### `GET /tags`: List Tags
List all tags
- Query: `ids`, `page_size`, `page`
- Returns: 200 `TagPage`; errors 403, 409, 422

### `POST /tags`: Create Tag
Create a new tag
- Headers: `X-Buttondown-Collision-Behavior`
- Body `TagInput` (application/json): `name`*, `color`*, `description`, `public_description`, `subscriber_editable`
- Returns: 200 `Tag`, 201 `Tag`; errors 400, 403, 409, 422

### `GET /tags/{id}`: Retrieve Tag
Retrieve a specific tag by its ID
- Returns: 200 `Tag`; errors 403, 404, 409

### `PATCH /tags/{id}`: Update Tag
Update a tag's properties
- Body `TagUpdateInput` (application/json): `name`, `color`, `description`, `public_description`, `secondary_id`, `subscriber_editable`
- Returns: 200 `Tag`; errors 400, 403, 404, 409, 422

### `DELETE /tags/{id}`: Delete Tag
Delete a tag
- Returns: 204; errors 403, 404, 409, 422

### `GET /tags/{id}/analytics`: Retrieve Tag Analytics
Retrieve analytics for a specific tag
- Returns: 200 `TagAnalytics`; errors 403, 404, 409

## users

### `GET /users`: List Users
List all users
- Query: `page`
- Returns: 200 `UserPage`; errors 403, 409

### `POST /users`: Create User
Invite a new user to the newsletter
- Body `UserInput` (application/json): `permissions`*, `email_address`*
- Returns: 201 `User`; errors 400, 403, 404, 409

### `GET /users/{id}`: Retrieve User
Retrieve a specific user by its ID
- Returns: 200 `User`; errors 403, 404, 409

### `PATCH /users/{id}`: Update User
Update a user's properties
- Body `UserUpdateInput` (application/json): `permissions`*
- Returns: 200 `User`; errors 400, 403, 404, 409

### `DELETE /users/{id}`: Delete User
Delete a user
- Returns: 204; errors 403, 404, 409

## webhooks

### `GET /webhooks`: List Webhooks
List all webhooks
- Query: `status`, `page`
- Returns: 200 `WebhookPage`; errors 403, 409, 422

### `POST /webhooks`: Create Webhook
Create a new webhook
- Body `WebhookInput` (application/json): `status`, `event_types`*, `url`*, `description`, `signing_key`
- Returns: 201 `Webhook`; errors 400, 403, 409, 422

### `GET /webhooks/{id}`: Retrieve Webhook
Retrieve a specific webhook by its ID
- Returns: 200 `Webhook`; errors 403, 404, 409

### `PATCH /webhooks/{id}`: Update Webhook
Update a webhook's properties
- Body `WebhookInput` (application/json): `status`, `event_types`*, `url`*, `description`, `signing_key`
- Returns: 200 `Webhook`; errors 400, 404, 409, 422

### `DELETE /webhooks/{id}`: Delete Webhook
Delete a webhook
- Returns: 204; errors 403, 404, 409

### `GET /webhooks/{id}/attempts`: Retrieve Webhook Attempts
Retrieve webhook attempts for a specific webhook
- Query: `status`, `page`
- Returns: 200 `WebhookAttemptOutputPage`; errors 403, 404, 409, 422

### `POST /webhooks/{id}/test`: Test Webhook
Send a test event to a webhook
- Query: `event_type`
- Returns: 204; errors 400, 404, 409, 422
