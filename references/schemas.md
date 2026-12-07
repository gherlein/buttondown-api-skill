# Buttondown API schemas

Generated 2026-12-07 from https://docs.buttondown.com/openapi.json by scripts/gen_reference.py. Do not edit by hand.

## Enums

- **APIRequestSource**: `api`, `app`, `axios`, `carrd`, `claude`, `cli`, `curl`, `cursor`, `gemini`, `go`, `llm`, `make`, `netlify`, `node`, `openai`, `perplexity`, `pipedream`, `powershell`, `python`, `ruby`, `windsurf`, `wordpress`, `zapier`
- **AccessLevel**: `none`, `read`, `write`
- **AdvertisingSKUStatus**: `active`, `inactive`
- **AdvertisingSlotStatus**: `expired`, `executed`, `finalized`, `held`, `open`, `sold`
- **ArchivalMode**: `archive_only`, `disabled`, `enabled`, `enabled_for_paid_subscribers`, `enabled_for_subscribers`
- **ArchiveImportSource**: `active_campaign`, `aweber_zip`, `beehiiv`, `blogger`, `buttondown`, `convertkit`, `convertkit_api`, `convertkit_v3`, `curated`, `doc_zip`, `drip`, `ghost`, `google`, `hey`, `html`, `html_zip`, `jekyll_zip`, `mailchimp`, `mailchimp_oauth`, `mailchimp_v2`, `mailchimp_v3`, `mailerlite`, `medium`, `other`, `outlook`, `pencilbooth`, `revue`, `rss`, `sandpaper`, `substack`, `substack_zip`, `tinyletter`, `tinyletter_csv`, `typepad`, `wordpress`, `write_as`
- **ArchiveImportStatus**: `failed`, `in_progress`, `not_started`, `succeeded`, `succeeded_with_errors`
- **ArchivePriceErrorCode**: `active_trial_offers`, `default_price`
- **ArchiveVisibility**: `disabled`, `enabled`, `enabled_for_paid_subscribers`, `enabled_for_subscribers`
- **AutomationActionType**: `add_tags`, `remove_tags`, `send_email`, `add_metadata`, `remove_metadata`, `change_email_address`, `gift_premium_subscription`, `ungift_premium_subscription`, `send_discord_invitation`, `send_github_invitation`, `create_subscriber`, `unsubscribe_subscriber`, `shopify_unsubscribe`, `shopify_resubscribe`, `shopify_set_tags`, `shopify_create_customer`, `send_notification`, `forward_reply`, `create_arena_post`, `create_bluesky_post`, `create_linkedin_post`, `create_mastodon_post`, `create_twitter_post`, `create_export`, `create_gift_subscriber`, `send_post_request`, `send_confirmation_reminder`, `update_email_type`
- **AutomationAttemptError**: `action_malformed`, `action_malformed__missing_recipient`, `action_malformed__missing_tag_ids`, `action_malformed__missing_url`, `action_malformed__unsupported_action_type`, `EMAIL_ALREADY_SENT`, `EMAIL_DOES_NOT_EXIST`, `EMAIL_EMPTY`, `EMAIL_INVALID_STATUS`, `event_malformed`, `ID_DOES_NOT_EXIST`, `INVALID_SUBSCRIBER`, `arena.misconfigured`, `bluesky.misconfigured`, `misconfigured__discord`, `misconfigured__github`, `misconfigured__linkedin`, `mastodon.misconfigured`, `misconfigured__shopify`, `twitter.misconfigured`, `NEWSLETTER_DISABLED`, `not_found`, `rate_limit`, `unauthorized`, `stripe_subscription_does_not_exist`, `SUBSCRIBER_INVALID`, `TAG_ALREADY_EXISTS`, `unexpected_error`
- **AutomationAttemptStatus**: `unprocessed`, `processed`, `failed`, `pending`, `skipped`
- **AutomationCreationErrorCode**: `delay_invalid`, `filter_invalid__tag`, `filter_invalid`, `action_invalid`, `filter_invalid__field`, `invalid_newsletter_id`, `trigger_action_invalid`, `action_invalid__missing_body_or_subject`
- **AutomationStatus**: `active`, `inactive`
- **BulkActionStatus**: `not_started`, `in_progress`, `processed`, `failed`
- **BulkActionType**: `add_notes`, `apply_tags`, `apply_metadata`, `rename_metadata`, `ban_subscribers`, `delete_subscribers`, `gift_subscribers`, `ungift_subscribers`, `reactivate_subscribers`, `mark_subscribers_as_not_spammy`, `resubscribe_subscribers`, `send_emails`, `unban_subscribers`, `send_reminders`, `unsubscribe_subscribers`, `delete_attachments`, `delete_emails`, `delete_images`, `update_email_types`, `update_archival_modes`, `update_commenting_modes`, `mark_inbox_items_read`, `delete_inbox_items`, `change_tags_colors`, `delete_comments`, `delete_surveys`, `delete_survey_responses`, `delete_tags`, `mark_comments_as_active`, `mark_comments_as_spammy`, `replay_events`, `reprocess_skipped_external_feed_items`, `update_survey_statuses`, `cancel_stripe_subscriptions`, `modify_stripe_subscriptions`, `pause_stripe_subscriptions`
- **Callout**: `first_send_on_sending_domain`
- **CollisionBehavior**: `no_op`, `add`, `overwrite`, `fail`
- **CommentStatus**: `pending`, `active`, `spammy`
- **CreateExportErrorCode**: `collection_empty_invalid`, `columns_empty_invalid`, `columns_invalid`
- **CreateFormErrorCode**: `slug_already_exists`, `tag_not_found`
- **CreateImportErrorCode**: `import_failure`, `invalid_archive`, `invalid_file_type`, `invalid_identifier`, `invalid_zip`, `missing_file`, `rate_limited`, `unsupported_pages`, `unsupported_pdf`
- **CreateNewsletterErrorCode**: `domain_incorrect`, `domain_path`, `domain_protocol`, `email_domain_conflicts_with_hosting_domain`, `email_domain_contains_at`, `email_domain_incorrect`, `email_domain_path`, `email_domain_protocol`, `email_domain_used_by_other_account`, `invalid_metadata`, `rate_limited`, `unclaimed_field_not_allowed`, `unclaimed_unavailable`, `username_already_exists`, `username_malformed`, `username_reserved`, `username_too_short`
- **CreatePriceErrorCode**: `invalid_amount`, `maximum_amount_too_high`, `minimum_amount_not_less_than_maximum`, `paid_subscriptions_uninitialized`, `product_deleted`, `suggested_amount_out_of_range`
- **CreateSurveyErrorCode**: `identifier_already_exists`
- **CreateSurveyResponseErrorCode**: `invalid_input`
- **CreateUserErrorCode**: `email_already_exists`
- **EmailCommentingMode**: `disabled`, `enabled`, `enabled_for_paid_subscribers`
- **EmailCreationErrorCode**: `body_contains_frontmatter`, `email_duplicate`, `email_not_confirmed`, `body_invalid`, `canonical_url_invalid`, `email_invalid`, `slug_invalid`, `subject_invalid`, `pay_per_email_billing_locked`, `publish_date_invalid`, `publish_date_missing`, `sending_requires_confirmation`, `status_invalid`, `tag_invalid`
- **EmailExcludableField**: `body`
- **EmailListErrorCode**: `creation_date_invalid`, `publish_date_invalid`
- **EmailSource**: `api`, `import`, `app`, `external_feed`, `smtp`
- **EmailStatus**: `draft`, `managed_by_rss`, `about_to_send`, `scheduled`, `in_flight`, `paused`, `deleted`, `errored`, `sent`, `partially_sent`, `imported`, `throttled`, `resending`, `transactional`
- **EmailType**: `public`, `private`, `premium`, `free`, `churned`, `archival`
- **ExportCollection**: `subscribers`, `emails`, `events`, `referrals`, `surveys`, `comments`, `requests`, `mentions`, `conversations`, `images`, `stripe_subscriptions`, `stripe_products`, `stripe_customers`, `stripe_prices`, `stripe_charges`
- **ExportFormat**: `csv`, `json`
- **ExportStatus**: `error`, `in_progress`, `not_started`, `ready`
- **ExternalEventType**: `advertising_slot.inquiry`, `advertising_slot.purchased`, `automation.invoked`, `date.day.started`, `date.month.started`, `date.week.started`, `date.year.started`, `bigcommerce.customer.created`, `bigcommerce.customer.updated`, `bigcommerce.order.created`, `bigcommerce.order.updated`, `email.created`, `email.deleted`, `email.send.started`, `email.sent`, `email.status.changed`, `email.updated`, `external_feed_item.created`, `export.completed`, `export.created`, `export.failed`, `firewall.blocked`, `mention.created`, `memberful.member.updated`, `memberful.subscription.created`, `memberful.subscription.deleted`, `note.created`, `note.deleted`, `patreon.member.updated`, `patreon.membership.created`, `patreon.membership.deleted`, `shopify.customer.created`, `shopify.customer.updated`, `social_mention.created`, `stripe.charge.succeeded`, `stripe.checkout.session.completed`, `stripe.customer.updated`, `stripe.invoice.upcoming`, `stripe.subscription.activated`, `stripe.subscription.churning`, `stripe.subscription.deactivated`, `subscriber.activation_bounced`, `subscriber.activation_clicked`, `subscriber.activation_complained`, `subscriber.activation_deferred`, `subscriber.activation_delivered`, `subscriber.activation_opened`, `subscriber.activation_rejected`, `subscriber.bounced`, `subscriber.changed_email`, `subscriber.churned`, `subscriber.clicked`, `subscriber.commented`, `subscriber.complained`, `subscriber.confirmed`, `subscriber.created`, `subscriber.deferred`, `subscriber.deleted`, `subscriber.delivered`, `subscriber.dropped_from_import`, `subscriber.imported`, `subscriber.opened`, `subscriber.paid`, `subscriber.paused`, `subscriber.resumed`, `subscriber.referred`, `subscriber.referred.paid`, `subscriber.rejected`, `subscriber.replied`, `subscriber.sent`, `subscriber.responded_to_survey`, `subscriber.tags.changed`, `subscriber.trial_ended`, `subscriber.trial_started`, `subscriber.type.changed`, `subscriber.unsubscribed`, `subscriber.updated`, `subscriber.viewed_checkout_page`, `survey.cleared_responses`, `survey.created`, `survey.deleted`, `survey.updated`, `form.created`, `form.deleted`, `form.updated`
- **ExternalFeedAutomationBehavior**: `draft`, `emails`
- **ExternalFeedAutomationCadence**: `every`, `daily`, `weekly`, `monthly`
- **ExternalFeedAutomationStatus**: `active`, `failing`, `inactive`, `deleted`
- **ExternalFeedItemStatus**: `unprocessed`, `irrelevant`, `errored`, `skipped`, `queued`, `processed`
- **FirewallReasonCode**: `comment_text_contains_link`, `email_address_capital_letters`, `email_address_contains_prohibited_string`, `email_address_domain_burst`, `email_address_domain_reputation`, `email_address_extant_subscriber_count`, `email_address_has_gravatar`, `email_address_local_part_has_many_periods`, `email_address_local_part_looks_generated`, `email_address_malformed`, `email_address_mx_record_is_valid`, `email_address_plus_single_number`, `email_address_plus_variant_burst`, `email_address_previous_evaluation`, `email_address_reputation`, `email_address_sandbox_test`, `email_address_tied_to_account`, `email_address_typo`, `embedded_form_honeypot`, `fingerprint_missing`, `ip_address_country_risk`, `ip_address_datacenter`, `ip_address_extant_subscriber_count`, `ip_address_previous_evaluation`, `ip_address_reputation`, `newsletter_has_prohibited_string`, `newsletter_resubmission_burst`, `newsletter_trust`, `newsletter_unconfirmed_burst`, `registration_without_prior_page_visit`, `subscriber_import_trusted_origin`, `text_contains_malicious_url`, `text_contains_prohibited_string`, `turnstile_response_token_is_valid`, `user_agent_known`, `user_agent_outdated`, `username_shannon_entropy`
- **FormStatus**: `active`, `inactive`
- **HostingDomainStatus**: `none`, `invalid`, `valid`
- **ImportSource**: `bare`, `beehiiv`, `buttondown`, `custom`, `flodesk`, `ghost`, `google`, `mailchimp`, `mailerlite`, `memberful`, `pencilbooth`, `sender_dot_net`, `sendy`, `shopify`, `sparkloop`, `squarespace`, `standard`, `substack`, `tinyletter`
- **ImportStatus**: `failed`, `in_progress`, `no_op`, `not_started`, `succeeded`, `validating`
- **ImportType**: `archive_import`, `subscriber_import`
- **InvitationStatus**: `pending`, `accepted`, `declined`, `revoked`, `owner`
- **ListPricesErrorCode**: `paid_subscriptions_uninitialized`
- **ListSubscribersErrorCode**: `invalid_tag`, `date_invalid`, `invalid_ordering`
- **NewsletterAnnouncementBarVisibility**: `disabled`, `everyone`, `free_only`, `logged_out_only`, `paid_only`
- **NewsletterArchiveTheme**: `classic`, `modern`, `lovelace`, `myrna`
- **NewsletterAuditingMode**: `disabled`, `enabled`, `aggressive`
- **NewsletterEmailTemplate**: `classic`, `custom`, `modern`, `plaintext`, `naked`
- **NewsletterLocale**: `cs-CZ`, `nl-NL`, `en-AU`, `en-CA`, `en-GB`, `en`, `et`, `fi-FI`, `fr`, `de`, `it`, `ja-JP`, `ne`, `nb-NO`, `pl-PL`, `pt-BR`, `pt-PT`, `ru`, `es`, `tr`, `sv-SE`
- **Operator**: `equals`, `not_equals`, `contains`, `not_contains`, `is_empty`, `is_not_empty`, `greater_than`, `less_than`
- **SegmentErrorCode**: `name_already_exists`
- **SendingDomainStatus**: `none`, `invalid`, `awaiting_ssl`, `failing`, `deliberately_cold`, `valid`
- **SnippetMode**: `fancy`, `naked`, `plaintext`
- **SocialAccountType**: `generic`, `ao3`, `arena`, `bandcamp`, `behance`, `bluesky`, `bookbub`, `bookshop`, `discord`, `etsy`, `facebook`, `github`, `goodreads`, `gumroad`, `instagram`, `itchio`, `kofi`, `letterboxd`, `linkedin`, `linktree`, `mastodon`, `medium`, `patreon`, `pinterest`, `reddit`, `soundcloud`, `spotify`, `steam`, `substack`, `telegram`, `threads`, `tiktok`, `tumblr`, `twitch`, `twitter`, `vimeo`, `youtube`
- **SubscriberInputValidationErrorCode**: `currency_mismatch`, `email_already_exists`, `email_blocked`, `email_empty`, `email_invalid`, `invalid_input`, `ip_address_spammy`, `metadata_invalid`, `newsletter_not_accepting_subscribers`, `payment_failed`, `promo_code_invalid`, `rate_limited`, `subscriber_already_exists`, `subscriber_already_premium`, `subscriber_blocked`, `subscriber_id_invalid`, `subscriber_suppressed`, `subscriber_type_invalid`, `tag_invalid`
- **SubscriberSource**: `admin`, `api`, `carrd`, `comment`, `embedded_form`, `form`, `import`, `memberful`, `netlify`, `organic`, `patreon`, `shopify`, `stripe`, `user`, `zapier`
- **SubscriberType**: `blocked`, `complained`, `churning`, `churned`, `gifted`, `unactivated`, `unpaid`, `undeliverable`, `premium`, `past_due`, `paused`, `regular`, `removed`, `trialed`, `unsubscribed`, `upcoming`
- **SubscriberUndeliverabilityReason**: `access_denied`, `authentication_issue`, `delivery_expired`, `domain_blocked`, `email_blocked`, `hard_bounce`, `ip_blocked`, `ip_undeliverable`, `malformed`, `on_esp_denylist`, `other`, `out_of_storage`, `problematic_url`, `rate_limited`, `spam`, `transient`, `disabled`, `does_not_exist`, `spf_failed`, `unreachable`
- **SurveyInputType**: `radio`, `checkbox`, `text`
- **SurveyResponseCadence**: `once`, `once_per_email`
- **SurveyStatus**: `active`, `inactive`
- **TagErrorCode**: `feature_disabled`, `name_already_exists`, `name_blank`, `name_invalid`, `name_too_long`
- **UpdateAutomationAttemptErrorCode**: `automation_attempt_not_found`, `invalid_status`
- **UpdateSubscriberErrorCode**: `email_already_exists`, `email_invalid`, `email_has_been_changed_too_many_times`, `firewall_blocked`, `metadata_invalid`, `subscriber_type_invalid`, `tag_invalid`
- **UpdateSurveyErrorCode**: `survey_has_responses`
- **WebhookAttemptStatus**: `unattempted`, `successful`, `failed`
- **WebhookStatus**: `enabled`, `disabled`

## Objects

### APIRequest
Represents a request to the API (api.buttondown.com).
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status_code`* (integer): The HTTP status code the API returned.
- `path`* (string): The request path (e.g. `/v1/subscribers`).
- `method`* (string): The HTTP method used (e.g. `GET`, `POST`).
- `source`* (APIRequestSource): Where the request originated (e.g. `api`, `dashboard`).
- `version`* (string): The API version the request was made against.
- `ip_address`* (string): The IP address the request was made from.
- `api_key_id` (string): The ID of the API key used, if authenticated via API key.
- `api_key_label` (string): The human-readable label of the API key used, if any.

### APIRequestDetail
Represents a request to the API (api.buttondown.com).
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status_code`* (integer): The HTTP status code the API returned.
- `path`* (string): The request path (e.g. `/v1/subscribers`).
- `method`* (string): The HTTP method used (e.g. `GET`, `POST`).
- `source`* (APIRequestSource): Where the request originated (e.g. `api`, `dashboard`).
- `version`* (string): The API version the request was made against.
- `ip_address`* (string): The IP address the request was made from.
- `api_key_id` (string): The ID of the API key used, if authenticated via API key.
- `api_key_label` (string): The human-readable label of the API key used, if any.
- `request_data`* (string): The raw request body, JSON-encoded as a string.
- `response_data` (string): The raw response body, JSON-encoded as a string, if retained.
- `headers`* (object): The request headers. UUIDs within header values are redacted.

### APIRequestList
A page of API requests, paginated by cursor.
- `results`* (APIRequest[]): The list of API requests on this page.
- `cursor` (string): An opaque cursor to pass back to fetch the next page, or null if this is the last page.

### Account
The account that owns the API key.
- `username`* (string): The username associated with the account.
- `email_address`* (string): The email address associated with the account.

### ActionInput
Request payload for an action to perform when the automation's trigger fires.
- `type`* (AutomationActionType): The type of action to perform.
- `metadata` (object): Configuration specific to the action type.
- `timing` (TimingInput): When to execute this action. Defaults to immediate if not specified.

### AdvertisingSlot
A dated slot in an advertising unit that a sponsor can buy.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `date`* (string): The date this advertising slot is scheduled for.
- `status`* (AdvertisingSlotStatus): The current status of the advertising slot.
- `invoice_url` (string): URL to the Stripe invoice PDF for this slot, if available.
- `sku_id`* (string): The ID of the advertising unit this slot belongs to.
- `submission_url`* (string): URL where the sponsor can submit their ad content.
- `sponsor_company`* (string): The name of the sponsoring company.
- `sponsor_email`* (string): The email address of the sponsor contact.
- `sponsor_name`* (string): The name of the sponsor contact.
- `content`* (string): The ad content text.
- `content_image_id` (string): The ID of the image attached to this ad, if any.
- `content_url`* (string): The URL the ad links to.
- `content_approved_at` (string): When the ad content was approved, if applicable.
- `content_rejected_at` (string): When the ad content was rejected, if applicable.
- `content_rejection_reason`* (string): The reason the ad content was rejected, if applicable.
- `content_submitted_at` (string): When the ad content was submitted for review.
- `inquiry_message`* (string): Optional message from the sponsor inquiry.

### AdvertisingSlotPage
A page of `AdvertisingSlot` results.
- `results`* (AdvertisingSlot[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### AdvertisingSlotUpdateInput
The request body for `PATCH /advertising_units/slots/{id}`.
- `content` (string): The ad content text.
- `content_approved_at` (string): When the ad content was approved.
- `content_image_id` (string): The ID of the image attached to this ad.
- `content_rejection_reason` (string): The reason the ad content was rejected.
- `content_url` (string): The URL the ad links to.
- `sponsor_company` (string): The name of the sponsoring company.
- `sponsor_email` (string): The email address of the sponsor contact.
- `sponsor_name` (string): The name of the sponsor contact.
- `status` (string): Set to 'approve', 'reject', 'hold_accept', or 'hold_decline' to update the slot status.

### AdvertisingUnit
A sponsorship offering, such as a classified ad, with the dates it is available.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status`* (AdvertisingSKUStatus): The current status of the advertising unit.
- `slots`* (AdvertisingSlot[]): The list of advertising slots for this unit.
- `title`* (string): The title of the advertising unit.
- `description`* (string): A description of the advertising unit.
- `behavior`* (string): The behavior type of the advertising unit.
- `url`* (string): The URL for the advertising unit's landing page.
- `price` (integer): The price in the smallest currency unit, or null if not set.
- `allows_html`* (boolean): Whether the advertising unit accepts HTML content.
- `allows_image`* (boolean): Whether the advertising unit accepts an image.
- `max_characters` (integer): Maximum number of characters allowed for the ad content.
- `submission_deadline_days`* (integer): Number of days before the slot date that content must be submitted.

### AdvertisingUnitInput
The request body for `POST /advertising_units`.
- `title`* (string): The title of the advertising unit.
- `description` (string): A description of the advertising unit.
- `behavior` (string): The behavior type of the advertising unit.
- `url` (string): The URL for the advertising unit's landing page.
- `price` (integer): The price in the smallest currency unit.
- `allows_html` (boolean): Whether the advertising unit accepts HTML content. Default `false`.
- `allows_image` (boolean): Whether the advertising unit accepts an image. Default `false`.
- `max_characters` (integer): Maximum number of characters allowed for the ad content.
- `submission_deadline_days` (integer): Number of days before the slot date that content must be submitted. Default `3`.

### AdvertisingUnitPage
A page of `AdvertisingUnit` results.
- `results`* (AdvertisingUnit[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### AdvertisingUnitUpdateInput
The request body for `PATCH /advertising_units/{id}`.
- `title` (string): The title of the advertising unit.
- `description` (string): A description of the advertising unit.
- `dates` (string[]): The dates for this advertising unit's slots. Omit it to leave the slots unchanged.
- `behavior` (string): The behavior type of the advertising unit.
- `url` (string): The URL for the advertising unit's landing page.
- `price` (integer): The price in the smallest currency unit.
- `allows_html` (boolean): Whether the advertising unit accepts HTML content.
- `allows_image` (boolean): Whether the advertising unit accepts an image.
- `max_characters` (integer): Maximum number of characters allowed for the ad content.
- `submission_deadline_days` (integer): Number of days before the slot date that content must be submitted.

### Analytics
Delivery and engagement counts for an email.
- `recipients` (integer): The number of subscribers the email was dispatched to. Default `0`.
- `attempts` (integer): The number of subscribers handed off to the email provider so far. It rises as the email sends, before deliveries are confirmed. Default `0`.
- `deliveries` (integer): The number of successful deliveries (recipients minus failures). Default `0`.
- `opens` (integer): The number of unique opens recorded. Default `0`.
- `clicks` (integer): The number of unique link clicks recorded. Default `0`.
- `temporary_failures` (integer): The number of temporary delivery failures (e.g. soft bounces). Default `0`.
- `permanent_failures` (integer): The number of permanent delivery failures (e.g. hard bounces). Default `0`.
- `unsubscriptions` (integer): The number of subscribers who unsubscribed after receiving this email. Default `0`.
- `complaints` (integer): The number of spam complaints recorded against this email. Default `0`.
- `survey_responses` (integer): The number of survey responses submitted from this email. Default `0`.
- `webmentions` (integer): The number of inbound webmentions received for this email. Default `0`.
- `page_views_lifetime` (integer): The total number of archive page views for this email since publication. Default `0`.
- `page_views_30` (integer): The number of archive page views in the last 30 days. Default `0`.
- `page_views_7` (integer): The number of archive page views in the last 7 days. Default `0`.
- `subscriptions` (integer): The number of new subscribers attributed to this email. Default `0`.
- `paid_subscriptions` (integer): The number of new paid subscribers attributed to this email. Default `0`.
- `replies` (integer): The number of reply emails received from subscribers. Default `0`.
- `comments` (integer): The number of comments posted on this email. Default `0`.
- `social_mentions` (integer): The number of social media mentions of this email. Default `0`.
- `temporary_failure_breakdown` (FailureBreakdownItem[]): Breakdown of temporary failures by reason code, sorted by count descending.
- `permanent_failure_breakdown` (FailureBreakdownItem[]): Breakdown of permanent failures by reason code, sorted by count descending.

### ApexAliasProvider
A DNS provider, and how it supports pointing an apex domain at another host.
- `id`* (string): Stable identifier for the DNS provider (e.g. `cloudflare`).
- `name`* (string): Human-readable name of the DNS provider.
- `apex_alias_support`* (string): How the provider supports pointing an apex/root domain at a CNAME target (e.g. CNAME flattening or ALIAS records).
- `wording_kind`* (string): Which copy variant to show for this provider's setup instructions.
- `nameserver_regexes`* (string[]): Patterns matched against a domain's nameservers to detect this provider.
- `support_doc_url`* (string): Link to the provider's own DNS documentation, when available.
- `side_notes`* (string): Provider-specific caveats to surface alongside the setup guidance.
- `buttondown_guide_url` (string): A first-party Buttondown setup guide for this provider, when one exists.
- `supports_nameserver_delegation` (boolean): Whether the provider lets customers delegate a child zone with NS records. Default `true`.
- `record_editor` (RecordEditor): How the provider's own record editor lays out a DNS record, when we've mapped it.

### Attachment
Attachments are files that can be included with your emails. Buttondown allows you to upload attachments to its secure S3 bucket and attach them to your emails. Supported file types include documents, images, audio files, and more.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `name`* (string): The name of the attachment.
- `file`* (string): The URL of the attachment file.
- `size`* (integer): The size of the attachment in bytes.

### AttachmentPage
A page of `Attachment` results.
- `results`* (Attachment[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### Automation
A rule that automatically performs actions in response to events.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `name`* (string): The name of the automation.
- `status`* (AutomationStatus): Whether the automation is enabled or disabled.
- `trigger`* (ExternalEventType): The event that causes this automation to run.
- `actions`* (AddMetadataAction | ArchivalModeAction | ArenaPostAction | CreateExportAction | CreateGiftSubscriberAction | CreateSubscriberAction | EmptyAction | ForwardReplyAction | PostAction | RemoveMetadataAction | SendEmailAction | SendNotificationAction | SendPostRequestAction | ShopifyCustomerAction | ShopifySetTagsAction | TagsAction[]): The actions to perform when the trigger fires.
- `filters`* (FilterGroup): Conditions that must be met for the automation to run.
- `metadata`* (object): Additional metadata for the automation.
- `should_evaluate_filter_after_delay`* (boolean): If true, filters are re-evaluated after the delay has passed.

### AutomationAttemptUpdateInput
The request body for `PATCH /subscribers/{id_or_email}/automations/{automation_attempt_id}`.
- `status`* (string): The status to set for the automation attempt. Only 'skipped' is allowed.

### AutomationForSubscriber
An automation attempt for a subscriber, with the actions it will run.
- `id`* (string): The ID of this automation attempt.
- `name`* (string): The name of the automation that was triggered.
- `status`* (AutomationAttemptStatus): The status of the automation attempt (e.g. `pending`, `completed`, `skipped`).
- `automation_id`* (string): The ID of the automation that was triggered.
- `execution_date`* (string): When the automation attempt is scheduled to execute (or executed).
- `actions`* (object[]): The resolved actions the automation will take for this subscriber.
- `error` (AutomationAttemptError): Code for why the attempt was skipped or failed; null when it succeeded, hasn't run yet, or was skipped by hand.

### AutomationForSubscriberPage
A page of `AutomationForSubscriber` results.
- `results`* (AutomationForSubscriber[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### AutomationInput
The request body for `POST /automations`.
- `name`* (string): The name of the automation.
- `trigger`* (ExternalEventType): The event that causes this automation to run.
- `actions`* (ActionInput[]): The actions to perform when the trigger fires.
- `filters` (FilterGroup): Conditions that must be met for the automation to run. Omit or pass null for no filter.
- `metadata` (object): Additional metadata for the automation.
- `should_evaluate_filter_after_delay` (boolean): If true, filters are re-evaluated after the delay has passed. Default `false`.

### AutomationPage
A page of `Automation` results.
- `results`* (Automation[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### AutomationSendDraftInput
The request body for `POST /automations/{id}/send-draft`.
- `subject`* (string): The subject of the draft email.
- `body`* (string): The body of the draft email.
- `template` (string): The template of the draft email.
- `attachment_ids` (string[]): The IDs of the attachments to send with the email.
- `recipients` (string[]): A list of email addresses to send the email to. Defaults to the account's email address.

### AutomationUpdateInput
The request body for `PATCH /automations/{id}`.
- `name` (string): The name of the automation.
- `status` (AutomationStatus): Whether the automation is enabled or disabled.
- `trigger` (ExternalEventType): The event that causes this automation to run.
- `timing` (TimingInput): When to execute the automation's actions.
- `actions` (ActionInput[]): The actions to perform when the trigger fires.
- `filters` (FilterGroup): Conditions that must be met for the automation to run.
- `metadata` (object): Additional metadata for the automation.
- `should_evaluate_filter_after_delay` (boolean): If true, filters are re-evaluated after the delay has passed.

### Book
A book that a newsletter recommends or sells.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `title`* (string): The title of the book.
- `url` (string): The URL where the book can be purchased or viewed.
- `image_url` (string): The URL of the book's cover image.
- `description` (string): A description of the book.
- `year` (integer): The year the book was published.
- `isbn` (string): The ISBN of the book.
- `shared` (boolean): Whether the book is displayed publicly on the archive. Default `true`.

### BookInput
The request body for `POST /books`.
- `title`* (string): The title of the book.
- `url` (string): The URL where the book can be purchased or viewed.
- `image_url` (string): The URL of the book's cover image.
- `description` (string): A description of the book.
- `year` (integer): The year the book was published.
- `isbn` (string): The ISBN of the book.
- `shared` (boolean): Whether the book is displayed publicly on the archive. Default `true`.

### BookPage
A page of `Book` results.
- `results`* (Book[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### BookUpdateInput
The request body for `PATCH /books/{id}`.
- `title` (string): The title of the book.
- `url` (string): The URL where the book can be purchased or viewed.
- `image_url` (string): The URL of the book's cover image.
- `description` (string): A description of the book.
- `year` (integer): The year the book was published.
- `isbn` (string): The ISBN of the book.
- `shared` (boolean): Whether the book is displayed publicly on the archive.

### BulkAction
A bulk action represents, well, a bulk action. It is used to perform actions on a large number of objects at once. For example, you can use it to delete a large number of emails, or to unsubscribe a large number of subscribers. The actions within a bulk action are processed serially by Buttondown; t
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `type`* (BulkActionType): The type of bulk action to perform.
- `metadata`* (object): Parameters for the bulk action. The exact shape depends on `type` — typically an `ids` list of object IDs to act on.
- `status`* (BulkActionStatus): The current processing status of the bulk action.
- `completion_date` (string): The date and time at which the bulk action was completed.

### BulkActionInput
The request body for `POST /bulk_actions`.
- `type`* (BulkActionType): The type of bulk action to perform.
- `metadata`* (object): Parameters for the bulk action. The exact shape depends on `type` — typically an `ids` list of object IDs to act on.

### CadenceMetadata
When an external feed sends its digest emails.
- `time` (string): Hour of the day (0-23, as a string) when emails should be generated.
- `weekday` (string): Day of the week when emails should be generated. Required when cadence is `weekly`.
- `monthday` (string | string): Day of the month when emails should be generated. Accepts a numeric day (`1`-`31`, clamped to the last day for shorter months), a weekday name (first such day of the month), `firstday`, or `lastday`. Required when cad...

### Comment
Comments are a way for subscribers to interact with newsletters. They're a way to provide feedback, ask questions, and generally engage with the content of an email. Comments exist in a tree structure; comments that reply to other comments are considered "children" of the parent comment.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `email_id`* (string): The ID of the email this comment is attached to.
- `subscriber_id` (string): The ID of the subscriber who posted the comment, or null if posted by the newsletter author.
- `parent_id` (string): The ID of the parent comment, if this comment is a reply to another comment.
- `text`* (string): The text content of the comment.
- `status`* (CommentStatus): The moderation status of the comment (e.g. `active`, `spammy`).
- `subscriber` (Subscriber): 
- `email` (Email): 

### CommentInput
The request body for `POST /comments`.
- `text`* (string): The text content of the comment.
- `parent_id` (string): The ID of the parent comment, if this comment is a reply to another comment.
- `email_id` (string): The ID of the email this comment is for. Required if parent_id is not provided.
- `subscriber_id` (string): The ID of the subscriber to attribute the comment to. If not provided, the comment is attributed to the newsletter author.

### CommentPage
A page of `Comment` results.
- `results`* (Comment[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### CommentUpdateInput
The request body for `PATCH /comments/{id}`.
- `status`* (string): The new status for the comment. Use 'active' to approve or 'spammy' to mark as spam.

### DelayInput
Request payload configuration for delaying an automation action.
- `value`* (string): The number of time units to delay.
- `unit`* (string): The unit of time for the delay.
- `time_of_day` (string): If set, the action will be executed at this time of day after the delay has passed.

### Email
Emails are why you're here on Buttondown, right? Creating an email via the API is just like creating one in the interface; it will instantly trigger sending actual emails, based on the tags and email type you provide.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `absolute_url`* (string): The canonical web URL of the email on the newsletter's archive.
- `analytics` (Analytics): Aggregate analytics for the email. Null until the email has been sent.
- `callouts` (Callout[]): A list of callouts that apply to this email — surfaced in the UI alongside analytics to flag context the reader should know about (e.g., first send on a custom sending domain).
- `attachments` (string[]): A list of attachment IDs present on the email. (See [Attachments](https://docs.buttondown.com/api-attachments-introduction) for more information.)
- `body`* (string): The body of the email, in either HTML or markdown format. Buttondown attempts to intelligently detect the format of the body automatically, but you can also specify the format explicitly by prepending the text with th...
- `canonical_url`* (string): The URL of the original source of the content.
- `commenting_mode`* (EmailCommentingMode): Controls whether subscribers can comment on this email.
- `description`* (string): A human-readable description of the email, used for archives and SEO.
- `archival_mode`* (ArchivalMode): Controls who can view this email in the archive.
- `email_type` (EmailType): The type of email. Defaults to `PUBLIC`. Deprecated: this is a legacy single-axis view derived from `archival_mode` (archive visibility) and `filters` (audience); prefer setting those directly. Because it is derived, ... Default `"public"`.
- `featured`* (boolean): Designated whether or not this email should be highlighted within the archives.
- `filters`* (FilterGroup): Tag-based filter rules determining which subscribers receive this email.
- `image`* (string): A primary image URL used when previewing the email on the web or in other contexts.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `modification_date`* (string): The date and time at which the object was last modified.
- `publish_date` (string): The date and time at which the email should be published in the future (for scheduled emails), or the date and time at which the email was published (for sent emails).
- `related_email_ids`* (string[]): A list of email IDs that are related to this email. Related emails are shown at the bottom of the email and archive pages.
- `secondary_id` (integer): An informal 'number' for the email, used in some templates ('This was issue #123').
- `should_trigger_pay_per_email_billing`* (boolean): Whether this email should trigger pay-per-email billing for paid subscribers. Use this to differentiate between free updates and premium newsletters.
- `slug` (string): A short, human-readable identifier for the email, used in the archive URL.
- `source`* (EmailSource): The source of the email.
- `status`* (EmailStatus): The current status of the email.
- `subject`* (string): The subject line for the email.
- `template` (NewsletterEmailTemplate): If present, this template overrides your newsletter's default email template.

### EmailEvent
Something that happened to an email for one subscriber, such as a delivery, open or click.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `subscriber_id` (string): The ID of the subscriber the event is attributed to, if any.
- `email_id` (string): The ID of the email the event is attributed to, if any.
- `automation_id` (string): The ID of the automation that sent the email, if any.
- `metadata`* (object): Event-type-specific metadata (e.g. clicked URL, bounce reason).
- `event_type`* (ExternalEventType): The type of event (e.g. `subscriber.delivered`, `subscriber.opened`, `email.sent`).
- `subscriber` (Subscriber): 
- `email` (Email): 
- `automation` (Automation): 

### EmailEventPage
A page of `EmailEvent` results.
- `results`* (EmailEvent[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### EmailFilter
A single condition that a subscriber must match to receive an email.
- `field`* (string | string): The subscriber attribute to evaluate. Must be a recognized field or a `subscriber.metadata.*` path.
- `operator`* (Operator): 
- `value`* (string): The value to compare the field against.

### EmailFilterGroup
A group of filters and nested groups, combined with `and` or `or`, that selects an email's audience.
- `filters`* (EmailFilter[]): The leaf-level filters to apply to the audience.
- `groups`* (EmailFilterGroup[]): The nested groups to apply to the audience.
- `predicate`* (string): The logical operator to use when combining filters.

### EmailInput
The request body for `POST /emails`.
- `attachments` (string[]): A list of attachment IDs present on the email. (See [Attachments](https://docs.buttondown.com/api-attachments-introduction) for more information.)
- `publish_date` (string): The date and time at which the email should be published in the future (for scheduled emails), or the date and time at which the email was published (for sent emails).
- `subject`* (string): The subject line for the email.
- `slug` (string): A short, human-readable identifier for the email, used in the archive URL.
- `description` (string): A human-readable description of the email, used for archives and SEO.
- `canonical_url` (string): The URL of the original source of the content.
- `image` (string): A primary image URL used when previewing the email on the web or in other contexts.
- `body` (string): The body of the email, in either HTML or markdown format. Buttondown attempts to intelligently detect the format of the body automatically, but you can also specify the format explicitly by prepending the text with th...
- `archival_mode` (ArchivalMode): Controls who can view this email in the archive. Default `"enabled"`.
- `email_type` (EmailType): The type of email. Defaults to `PUBLIC`. Deprecated: this is a legacy single-axis view derived from `archival_mode` (archive visibility) and `filters` (audience); prefer setting those directly. Because it is derived, ... Default `"public"`.
- `status` (EmailStatus): The status of the email (e.g. `draft`, `about_to_send`, `sent`, `scheduled`). Default `"about_to_send"`.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `secondary_id` (integer): An informal 'number' for the email, used in some templates (e.g. 'This was issue #123').
- `filters` (EmailFilterGroup): Tag-based filter rules determining which subscribers receive this email. Default `{"filters": [], "groups": [], "predicate": "and"}`.
- `template` (NewsletterEmailTemplate): If present, this template overrides your newsletter's default email template.
- `commenting_mode` (EmailCommentingMode): Controls whether subscribers can comment on this email. Default `"enabled"`.
- `related_email_ids` (string[]): IDs of emails related to this one. Shown at the bottom of the email and archive pages.
- `featured` (boolean): Designated whether or not this email should be highlighted within the archives. Default `false`.
- `should_trigger_pay_per_email_billing` (boolean): Whether this email should trigger pay-per-email billing for paid subscribers. Use this to differentiate between free updates and premium newsletters. Default `false`.

### EmailPage
A page of `Email` results.
- `results`* (Email[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### EmailTransition
A change to a subscriber's email address.
- `date`* (string): When the email address change took effect.
- `old_email_address` (string): The subscriber's previous email address, or null for the initial address.
- `new_email_address`* (string): The subscriber's email address after the transition.

### EmailUpdateInput
The request body for `PATCH /emails/{id}`.
- `attachments` (string[]): A list of attachment IDs present on the email. (See [Attachments](https://docs.buttondown.com/api-attachments-introduction) for more information.)
- `publish_date` (string | string): The date and time at which the email should be published in the future (for scheduled emails), or the date and time at which the email was published (for sent emails). Pass `"none"` to clear a scheduled date.
- `subject` (string): The subject line for the email.
- `description` (string): A human-readable description of the email, used for archives and SEO.
- `canonical_url` (string): The URL of the original source of the content.
- `body` (string): The body of the email, in either HTML or markdown format. Buttondown attempts to intelligently detect the format of the body automatically, but you can also specify the format explicitly by prepending the text with th...
- `archival_mode` (ArchivalMode): Controls who can view this email in the archive.
- `email_type` (EmailType): The type of email. Defaults to `PUBLIC`. Deprecated: this is a legacy single-axis view derived from `archival_mode` (archive visibility) and `filters` (audience); prefer setting those directly. Because it is derived, ...
- `status` (EmailStatus): The status of the email (e.g. `draft`, `about_to_send`, `sent`, `scheduled`).
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `image` (string): A primary image URL used when previewing the email on the web or in other contexts.
- `slug` (string): A short, human-readable identifier for the email, used in the archive URL.
- `secondary_id` (integer): An informal 'number' for the email, used in some templates (e.g. 'This was issue #123').
- `filters` (EmailFilterGroup): Tag-based filter rules determining which subscribers receive this email.
- `template` (NewsletterEmailTemplate | string): If present, this template overrides your newsletter's default email template. Pass `"none"` to clear an override.
- `commenting_mode` (EmailCommentingMode): Controls whether subscribers can comment on this email.
- `related_email_ids` (string[]): IDs of emails related to this one. Shown at the bottom of the email and archive pages.
- `featured` (boolean): Designated whether or not this email should be highlighted within the archives.
- `should_trigger_pay_per_email_billing` (boolean): Whether this email should trigger pay-per-email billing for paid subscribers. Use this to differentiate between free updates and premium newsletters.

### Empty
An empty response body.

### Export
Some software applications may want programmatic access to their newsletter exports. This assists with a few niche use cases, such as regular backups or data ingestion (into a data warehouse), or post-publishing processes that hinge on email events.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `collections`* (ExportCollection[]): The [collections](https://docs.buttondown.com/api-exports-collections) of objects to export.
- `parameters` (object): Parameters to pass to the exporter. These are specific to the collection and format, and constrain the export.
- `format` (ExportFormat): The [format](https://docs.buttondown.com/api-exports-format) of the export files. Default `"csv"`.
- `columns` (string[]): If provided, the export will only include these columns.
- `url` (string): The URL of the export file. This is only available after the export has completed.
- `completion_date` (string): The date and time the export completed.
- `status`* (ExportStatus): The status of the export.

### ExportInput
The request body for `POST /exports`.
- `collections`* (ExportCollection[]): The [collections](https://docs.buttondown.com/api-exports-collections) of objects to export.
- `parameters` (object): Parameters to pass to the exporter. These are specific to the collection and format, and constrain the export.
- `format` (ExportFormat): The [format](https://docs.buttondown.com/api-exports-format) of the export files. Default `"csv"`.
- `columns` (string[]): If provided, the export will only include these columns.

### ExportPage
A page of `Export` results.
- `results`* (Export[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ExternalFeed
An automation is a one-to-one mapping between an external RSS feed and an action to be performed when new items are detected in that feed. Right now, Buttondown offers two actions:
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `last_checked_date` (string): The most recent date and time this feed was checked for new items.
- `status`* (ExternalFeedAutomationStatus): The current status of the external feed automation.
- `error` (string): A human-readable explanation of why this feed is failing, if it is. Null when the feed is reachable.
- `behavior`* (ExternalFeedAutomationBehavior): Whether feed items are sent immediately or drafted for manual review.
- `cadence`* (ExternalFeedAutomationCadence): How frequently this feed should create or draft emails.
- `cadence_metadata`* (object): Additional scheduling details for the selected cadence. `time` is required for `daily`/`weekly`/`monthly` cadences; `weekday` is required for `weekly`; `monthday` is required for `monthly`. See the [cadence metadata r...
- `filters`* (FilterGroup): Tag-based filtering rules used to decide which subscribers receive feed-generated emails.
- `url`* (string): The URL of the RSS feed to poll for new items.
- `subject`* (string): The subject line template for emails generated from this feed.
- `body`* (string): The body template for emails generated from this feed.
- `label`* (string): An optional internal label for this feed.
- `metadata` (object): Metadata to be passed to emails rendered by this RSS feed.
- `skip_old_items`* (boolean): Skip items with publish date older than one day from when they're discovered

### ExternalFeedInput
The request body for `POST /external_feeds`.
- `url`* (string): The URL of the RSS feed to poll for new items.
- `behavior`* (ExternalFeedAutomationBehavior): The [behavior](https://docs.buttondown.com/api-external-feed-behavior) of the external feed.
- `cadence`* (ExternalFeedAutomationCadence): How frequently this feed should create or draft emails.
- `cadence_metadata` (CadenceMetadata): Additional scheduling details for the selected cadence. `time` is required for `daily`/`weekly`/`monthly` cadences; `weekday` is required for `weekly`; `monthday` is required for `monthly`. See the [cadence metadata r...
- `filters`* (FilterGroup): Tag-based filtering rules used to decide which subscribers receive feed-generated emails.
- `subject`* (string): The subject line template for emails generated from this feed.
- `body`* (string): The body template for emails generated from this feed.
- `label` (string): An optional internal label for this feed.
- `metadata` (object): Metadata to be passed to emails rendered by this RSS feed.
- `skip_old_items` (boolean): Skip items with publish date older than one day from when they're discovered Default `false`.

### ExternalFeedItem
An external feed item is a single item in an external RSS feed. It is created automatically by Buttondown when a new item is detected in an external feed. External feed items are immutable and cannot be modified or deleted.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status`* (ExternalFeedItemStatus): The processing status of this feed item.
- `url`* (string): The canonical URL of the feed item.
- `publish_date`* (string): The publication date parsed from the feed item.
- `title`* (string): The title of the feed item.
- `description`* (string): The description excerpt parsed from the feed item.
- `content`* (string): The full content parsed from the feed item.
- `author`* (string): The author name parsed from the feed item.
- `enclosure` (string): The featured image or media URL parsed from the feed item, if any.
- `email_id` (string): The ID of the generated email for this feed item, if one exists.
- `email` (Email): If expanded, the email generated from this feed item.

### ExternalFeedItemPage
A page of `ExternalFeedItem` results.
- `results`* (ExternalFeedItem[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ExternalFeedPage
A page of `ExternalFeed` results.
- `results`* (ExternalFeed[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ExternalFeedUpdateInput
The request body for `PATCH /external_feeds/{id}`.
- `behavior` (ExternalFeedAutomationBehavior): 
- `cadence` (ExternalFeedAutomationCadence): 
- `cadence_metadata` (CadenceMetadata): Additional scheduling details for the selected cadence. `time` is required for `daily`/`weekly`/`monthly` cadences; `weekday` is required for `weekly`; `monthday` is required for `monthly`. See the [cadence metadata r...
- `filters` (FilterGroup): 
- `subject` (string): The subject line template for emails generated from this feed.
- `body` (string): The body template for emails generated from this feed.
- `label` (string): An optional internal label for this feed.
- `status` (string): The current status of the external feed automation.
- `metadata` (object): Metadata to be passed to emails rendered by this RSS feed.
- `skip_old_items` (boolean): Skip items with publish date older than one day from when they're discovered

### FailureBreakdownItem
A single failure reason with its count.
- `code`* (string): The failure reason code (e.g. 'hard_bounce', 'spam')
- `count`* (integer): Number of failures with this reason

### Filter
A filter is a single condition that can be evaluated against a [Subscriber](/api-subscribers-retrieve). It has a field, an operator, and a value:
- `field`* (string): The path to the subscriber field to evaluate, such as `subscriber.tags`.
- `operator`* (Operator): 
- `value`* (string): The value to compare the field against. Tag filters take the tag's ID, not its name.

### FilterGroup
Buttondown's filtering schema can be used for multiple things:
- `filters`* (Filter[]): The leaf-level filters to apply to the audience.
- `groups`* (FilterGroup[]): The nested groups to apply to the audience.
- `predicate`* (string): The logical operator to use when combining filters (either 'and' or 'or').

### FirewallReason
A reason the firewall flagged a subscriber.
- `code`* (FirewallReasonCode): The code of the firewall facet that flagged this subscriber.
- `reason`* (string): Human-readable explanation for why we flagged the subscriber.

### Form
A hosted subscribe form with its own page, content and styling.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `title`* (string): The human-readable title of the form, shown in the UI and on the hosted form page.
- `slug`* (string): A URL-safe identifier used in the form's hosted URL (e.g. `/forms/{slug}`). Must be unique per newsletter.
- `body`* (string): Markdown body rendered above the subscribe fields on the hosted form page.
- `css`* (string): Custom CSS applied to the hosted form page.
- `success_body`* (string): Markdown shown to the subscriber after a successful submission.
- `surveys`* (string[]): IDs of surveys to attach to this form. Responses are associated with the submitting subscriber.
- `tags`* (string[]): UUIDs or TypeIDs of tags applied to subscribers who sign up through this form.
- `admin`* (boolean): If true, the form acts as an admin-only signup form — it skips confirmation and can accept additional subscriber fields.
- `status`* (FormStatus): The status of the form. Only `active` forms accept submissions.
- `subscriber_count`* (integer): The number of subscribers who signed up through this form.
- `confirmed_subscriber_count`* (integer): The number of confirmed subscribers who signed up through this form.
- `page_view_count`* (integer): The number of page views for this form.

### FormInput
The request body for `POST /forms`.
- `title`* (string): The human-readable title of the form, shown in the UI and on the hosted form page.
- `slug`* (string): A URL-safe identifier used in the form's hosted URL (e.g. `/forms/{slug}`). Must be unique per newsletter.
- `body` (string): Markdown body rendered above the subscribe fields on the hosted form page.
- `css` (string): Custom CSS applied to the hosted form page.
- `success_body` (string): Markdown shown to the subscriber after a successful submission.
- `surveys` (string[]): IDs of surveys to attach to this form. Responses are associated with the submitting subscriber.
- `tags` (string[]): UUIDs or TypeIDs of tags applied to subscribers who sign up through this form.
- `admin` (boolean): If true, the form acts as an admin-only signup form — it skips confirmation and can accept additional subscriber fields. Default `false`.
- `status` (FormStatus): The status of the form. Only `active` forms accept submissions. Default `"active"`.

### FormPage
A page of `Form` results.
- `results`* (Form[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### FormUpdateInput
The request body for `PATCH /forms/{id}`.
- `title` (string): The human-readable title of the form, shown in the UI and on the hosted form page.
- `slug` (string): A URL-safe identifier used in the form's hosted URL (e.g. `/forms/{slug}`). Must be unique per newsletter.
- `body` (string): Markdown body rendered above the subscribe fields on the hosted form page.
- `css` (string): Custom CSS applied to the hosted form page.
- `success_body` (string): Markdown shown to the subscriber after a successful submission.
- `surveys` (string[]): IDs of surveys to attach to this form. Responses are associated with the submitting subscriber.
- `tags` (string[]): UUIDs or TypeIDs of tags applied to subscribers who sign up through this form.
- `admin` (boolean): If true, the form acts as an admin-only signup form — it skips confirmation and can accept additional subscriber fields.
- `status` (FormStatus): The status of the form. Only `active` forms accept submissions.

### History
A past value of one field of an email.
- `history_id`* (integer): A monotonically increasing history entry ID.
- `creation_date`* (string): The date and time at which the object was first created.
- `value`* (string): The field's value at the time of this history entry.
- `user_id` (string): The ID of the user who made this change, if attributable.
- `user` (User): If expanded, the user who made this change.

### HistoryPage
A page of `History` results.
- `results`* (History[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### HostingDomainRecord
A custom hosting domain, its verification status, and its DNS records.
- `domain`* (string): The custom hosting domain being verified.
- `record_type`* (string): The DNS record type the domain should use (typically `CNAME`).
- `data`* (string[]): The record values currently observed at the domain, if any.
- `nameservers` (string[]): The domain's nameservers, used to detect its DNS provider.
- `apex_alias_provider` (ApexAliasProvider): 
- `status`* (HostingDomainStatus): 

### Image
Images are, well, images! Buttondown allows you to upload images to its secure S3 bucket and do with them what you will. This is sort of an odd duck of an API, to be sure, but if you want to be able to do things like draft and send emails completely on your iPad you need a surefire way of creating i
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `image`* (string): The URL of the image.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...

### ImagePage
A page of `Image` results.
- `results`* (Image[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ImageUpdateInput
The request body for `PATCH /images/{id}`.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...

### Import
Imports bring data into Buttondown in bulk. A subscriber import reads a CSV of subscribers. An archive import brings over your back catalog of emails from another platform, from an export file or from that platform's API, and can start subscriber imports of its own for the lists of subscribers it fi
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `type`* (ImportType): The type of import.
- `status`* (ImportStatus | ArchiveImportStatus): The current status of the import.
- `source`* (ImportSource | ArchiveImportSource): Where the import's data comes from: the detected source of a subscriber CSV, or the platform an archive import reads.
- `label` (string): An optional label for the import.
- `metadata` (object): Metadata about a subscriber import, such as detected column mappings. Always empty for archive imports.
- `results` (ImportResult): The results of a subscriber import, available after completion.
- `error_message` (string): Archive imports only: why the import failed or, if it succeeded with errors, which emails couldn't be imported.
- `email_count` (integer): Archive imports only: the number of emails the import has brought in so far.
- `subscriber_imports` (Import[]): Archive imports only: the subscriber imports this import started, one per list of subscribers found in the source. Each one runs (and can fail) on its own once the archive import succeeds.

### ImportPage
A page of `Import` results.
- `results`* (Import[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ImportResult
The counts of subscribers and tags that an import created, updated or rejected.
- `new_subscribers` (integer): The number of new subscribers created by the import.
- `updated_subscribers` (integer): The number of existing subscribers updated by the import.
- `existing_subscribers` (integer): The number of subscribers that already existed and were skipped.
- `reason_to_bad_subscribers` (object): A mapping of error reasons to the list of email addresses that failed for that reason.
- `new_tags` (integer): The number of new tags created by the import.

### Newsletter
You will likely not need to interact with your newsletter settings programmatically, but if you do, this is the endpoint for you. You can create, update, and list newsletters via the API; this is ideal for integrating with Buttondown as a headless email or newsletter provider (e.g. for a SaaS produc
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `announcement_bar_background_color` (string): The background color for the announcement bar on your archive page. Must be a valid hex color code.
- `announcement_bar_text` (string): Text displayed in the announcement bar on your archive page. Useful for promotions, updates, or calls to action.
- `announcement_bar_visibility` (NewsletterAnnouncementBarVisibility): Controls who sees the announcement bar on your archive page. Default `"disabled"`.
- `api_key`* (string): Your primary API key for this newsletter, used for authenticating API requests. Null when the request uses an OAuth token or a secondary API key.
- `archive_theme` (NewsletterArchiveTheme): The visual theme for your newsletter's archive page. See [archive themes](https://docs.buttondown.com/customizing-web-design) for previews. Default `"modern"`.
- `archive_visibility` (ArchiveVisibility): Controls who can see your newsletter's archive on the web. `disabled` turns the archive off, `enabled` makes it public, `enabled_for_subscribers` limits it to confirmed subscribers, and `enabled_for_paid_subscribers` ... Default `"enabled"`.
- `auditing_mode` (NewsletterAuditingMode): The auditing mode for your newsletter, which controls spam and abuse protection. See [the Firewall](https://docs.buttondown.com/firewall) for more information.
- `css` (string): Custom CSS styling applied to your newsletter emails. See [CSS customization](https://docs.buttondown.com/customizing-email-design#adding-custom-css) for more information.
- `custom_churn_email_body` (string): Custom body content for the email sent when a paid subscriber cancels. Supports template tags like `{{ subscriber.email }}` and `{{ newsletter.name }}`.
- `custom_churn_email_subject` (string): Custom subject line for the email sent when a paid subscriber cancels. Supports template tags like `{{ newsletter.name }}`.
- `custom_churn_email_template` (NewsletterEmailTemplate): The email template to use for churn emails. If not set, uses the newsletter's default template.
- `custom_email_template` (string): The identifier for a custom email template. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options.
- `custom_expired_trial_notification_body` (string): Custom body content for the email sent when a subscriber's free trial expires. Supports template tags.
- `custom_expired_trial_notification_subject` (string): Custom subject line for the email sent when a subscriber's free trial expires. Supports template tags.
- `custom_gift_subscription_email_body` (string): Custom body content for the email sent when someone receives a gift subscription. Supports template tags.
- `custom_gift_subscription_email_subject` (string): Custom subject line for the email sent when someone receives a gift subscription. Supports template tags.
- `custom_gift_unsubscription_email_body` (string): Custom body content for the email sent when a gift subscription ends. Supports template tags.
- `custom_gift_unsubscription_email_subject` (string): Custom subject line for the email sent when a gift subscription ends. Supports template tags.
- `custom_gift_unsubscription_email_template` (NewsletterEmailTemplate): The email template to use for gift unsubscription emails. If not set, uses the newsletter's default template.
- `custom_premium_confirmation_email_body` (string): Custom body content for the email sent when a subscriber upgrades to a paid plan. Supports template tags.
- `custom_premium_confirmation_email_subject` (string): Custom subject line for the email sent when a subscriber upgrades to a paid plan. Supports template tags.
- `custom_premium_confirmation_email_template` (NewsletterEmailTemplate): The email template to use for premium confirmation emails. If not set, uses the newsletter's default template.
- `custom_subscription_confirmation_email_subject` (string): Custom subject line for the double opt-in confirmation email sent to new subscribers. Supports template tags.
- `custom_subscription_confirmation_email_template` (NewsletterEmailTemplate): The email template to use for subscription confirmation emails. If not set, uses the newsletter's default template.
- `custom_subscription_confirmation_email_text` (string): Custom body content for the double opt-in confirmation email. Must contain `{{ confirmation_url }}` as an HTML or Markdown link.
- `custom_subscription_confirmation_reminder_email_subject` (string): Custom subject line for the reminder email sent to subscribers who haven't confirmed. Supports template tags.
- `custom_subscription_confirmation_reminder_email_text` (string): Custom body content for the reminder email sent to subscribers who haven't confirmed. Supports template tags.
- `custom_subscription_confirmed_email_subject` (string): Custom subject line for the email sent after a subscriber confirms their subscription. Supports template tags.
- `custom_subscription_confirmed_email_template` (NewsletterEmailTemplate): Set to `naked` to send `custom_subscription_confirmed_email_text` without Buttondown's layout. All other values, including null, use the standard layout.
- `custom_subscription_confirmed_email_text` (string): Custom body content for the email sent after a subscriber confirms their subscription. Supports template tags.
- `description`* (string): A brief description of your newsletter, displayed on your public archive page and used for SEO.
- `domain` (string): The custom domain where your newsletter archives are hosted (e.g., 'newsletter.example.com'). See [custom domains](https://docs.buttondown.com/hosting-on-a-custom-domain) for setup instructions.
- `email_address` (string): The 'From' email address used when sending your newsletter. Must be verified before use.
- `email_domain` (string): The custom domain from which your newsletter emails are sent (e.g., 'mail.example.com'). See [sending domains](https://docs.buttondown.com/sending-from-a-custom-domain) for setup instructions.
- `enabled_features` (string[]): A list of features enabled for your newsletter. Common values include 'archives', 'portal', 'surveys', 'comments', 'paid_subscriptions', 'automations', 'webhooks', 'tracking', and 'referrals'.
- `footer` (string): HTML content displayed at the bottom of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `from_name` (string): The display name shown in the 'From' field of your emails (e.g., 'Jane from Acme Newsletter').
- `header` (string): HTML content displayed at the top of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `hosting_domain_status` (HostingDomainStatus): The DNS verification status of your custom hosting domain. Read-only; see `/newsletters/{id}/hosting-domain` for the underlying records. Default `"none"`.
- `icon` (string): URL to your newsletter's icon image, used as a favicon and in various UI contexts.
- `icon_alt_text` (string): Alt text for the newsletter icon, used by screen readers and shown when the image cannot load.
- `image` (string): URL to your newsletter's header or branding image, displayed on archive pages and in social previews.
- `locale` (NewsletterLocale): The language/locale for your newsletter's UI elements (confirmation emails, unsubscribe pages, etc.). See [localization](https://docs.buttondown.com/localization) for supported locales. Default `"en"`.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `name`* (string): The display name of your newsletter, shown to subscribers and on your archive page.
- `reply_to_address` (string): An alternative email address that receives replies to your newsletter emails, instead of the sending address.
- `sending_domain_status` (SendingDomainStatus): The DNS verification status of your custom sending domain. Read-only; see `/newsletters/{id}/sending-domain` for the underlying records. Default `"none"`.
- `sharing_networks` (string[]): A list of social networks to show share buttons for on your archive pages.
- `socials` (SocialAccountSchema[]): A list of social media accounts linked to your newsletter, displayed on your archive page. Each entry has a `type`, `url`, and optional `label`.
- `sort` (string): The default sorting method for listing subscribers or messages. Example values: 'creation_date', '-creation_date', 'email_address'. Default `"creation_date"`.
- `subscription_confirmation_redirect_url` (string): A URL to redirect subscribers to after they confirm their subscription via double opt-in.
- `subscription_redirect_url` (string): A URL to redirect subscribers to immediately after they submit the subscription form (before confirmation).
- `template` (NewsletterEmailTemplate): The default email template for your newsletter. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options. Default `"modern"`.
- `test_mode` (boolean): Whether test mode is enabled. When enabled, emails are not actually sent to subscribers, useful for testing automations and workflows. Default `false`.
- `theme_configuration` (object): Custom theme configuration (variables) for your newsletter. These can be referenced in your CSS and templates to maintain consistent styling.
- `timezone` (string): The timezone used for scheduling and displaying dates in your newsletter (e.g., 'America/New_York', 'Europe/London'). Default `"Etc/UTC"`.
- `tint_color` (string): The accent color for your newsletter's emails, applied to links and buttons. Your archive's accent color is set separately, by its theme. Must be a valid hex color code. Default `"#0069FF"`.
- `username`* (string): The unique URL-safe identifier for your newsletter, used in your archive URL (e.g., 'buttondown.com/username').
- `web_css` (string): Custom CSS styling applied to your newsletter's web presence (archive pages, subscription forms, etc.).

### NewsletterInput
The request body for `POST /newsletters`.
- `announcement_bar_background_color` (string | string): The background color for the announcement bar on your archive page. Must be a valid hex color code.
- `announcement_bar_text` (string): Text displayed in the announcement bar on your archive page. Useful for promotions, updates, or calls to action.
- `announcement_bar_visibility` (NewsletterAnnouncementBarVisibility): Controls who sees the announcement bar on your archive page. Default `"disabled"`.
- `archive_theme` (NewsletterArchiveTheme): The visual theme for your newsletter's archive page. See [archive themes](https://docs.buttondown.com/customizing-web-design) for previews. Default `"modern"`.
- `archive_visibility` (ArchiveVisibility): Controls who can see your newsletter's archive on the web. `disabled` turns the archive off, `enabled` makes it public, `enabled_for_subscribers` limits it to confirmed subscribers, and `enabled_for_paid_subscribers` ...
- `auditing_mode` (NewsletterAuditingMode): The auditing mode for your newsletter, which controls spam and abuse protection. See [the Firewall](https://docs.buttondown.com/firewall) for more information.
- `css` (string): Custom CSS styling applied to your newsletter emails. See [CSS customization](https://docs.buttondown.com/customizing-email-design#adding-custom-css) for more information.
- `custom_email_template` (string): The identifier for a custom email template. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options.
- `description`* (string): A brief description of your newsletter, displayed on your public archive page and used for SEO.
- `domain` (string): The custom domain where your newsletter archives are hosted (e.g., 'newsletter.example.com'). See [custom domains](https://docs.buttondown.com/hosting-on-a-custom-domain) for setup instructions.
- `email_address` (string): The 'From' email address used when sending your newsletter. Must be verified before use.
- `email_domain` (string): The custom domain from which your newsletter emails are sent (e.g., 'mail.example.com'). See [sending domains](https://docs.buttondown.com/sending-from-a-custom-domain) for setup instructions.
- `enabled_features` (string[]): A list of features enabled for your newsletter. Common values include 'archives', 'portal', 'surveys', 'comments', 'paid_subscriptions', 'automations', 'webhooks', 'tracking', and 'referrals'.
- `footer` (string): HTML content displayed at the bottom of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `from_name` (string): The display name shown in the 'From' field of your emails (e.g., 'Jane from Acme Newsletter').
- `header` (string): HTML content displayed at the top of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `icon` (string): URL to your newsletter's icon image, used as a favicon and in various UI contexts.
- `icon_alt_text` (string): Alt text for the newsletter icon, used by screen readers and shown when the image cannot load.
- `image` (string): URL to your newsletter's header or branding image, displayed on archive pages and in social previews.
- `locale` (NewsletterLocale): The language/locale for your newsletter's UI elements (confirmation emails, unsubscribe pages, etc.). See [localization](https://docs.buttondown.com/localization) for supported locales. Default `"en"`.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `name`* (string): The display name of your newsletter, shown to subscribers and on your archive page.
- `reply_to_address` (string): An alternative email address that receives replies to your newsletter emails, instead of the sending address.
- `socials` (SocialAccountSchema[]): A list of social media accounts linked to your newsletter, displayed on your archive page. Each entry has a `type`, `url`, and optional `label`.
- `subscription_confirmation_redirect_url` (string): A URL to redirect subscribers to after they confirm their subscription via double opt-in.
- `subscription_redirect_url` (string): A URL to redirect subscribers to immediately after they submit the subscription form (before confirmation).
- `template` (NewsletterEmailTemplate): The default email template for your newsletter. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options. Default `"modern"`.
- `test_mode` (boolean): Whether test mode is enabled. When enabled, emails are not actually sent to subscribers, useful for testing automations and workflows.
- `theme_configuration` (object): Custom theme configuration (variables) for your newsletter. These can be referenced in your CSS and templates to maintain consistent styling.
- `timezone` (string): The timezone used for scheduling and displaying dates in your newsletter (e.g., 'America/New_York', 'Europe/London'). Default `"Etc/UTC"`.
- `tint_color` (string): The accent color for your newsletter's emails, applied to links and buttons. Your archive's accent color is set separately, by its theme. Must be a valid hex color code. Default `"#0069FF"`.
- `username`* (string): The unique URL-safe identifier for your newsletter, used in your archive URL (e.g., 'buttondown.com/username').
- `web_css` (string): Custom CSS styling applied to your newsletter's web presence (archive pages, subscription forms, etc.).

### NewsletterPage
A page of `Newsletter` results.
- `results`* (Newsletter[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### NewsletterUpdateInput
The request body for `PATCH /newsletters/{id}`.
- `announcement_bar_background_color` (string | string): The background color for the announcement bar on your archive page. Must be a valid hex color code.
- `announcement_bar_text` (string): Text displayed in the announcement bar on your archive page. Useful for promotions, updates, or calls to action.
- `announcement_bar_visibility` (NewsletterAnnouncementBarVisibility): Controls who sees the announcement bar on your archive page.
- `archive_theme` (NewsletterArchiveTheme): The visual theme for your newsletter's archive page. See [archive themes](https://docs.buttondown.com/customizing-web-design) for previews.
- `archive_visibility` (ArchiveVisibility): Controls who can see your newsletter's archive on the web. `disabled` turns the archive off, `enabled` makes it public, `enabled_for_subscribers` limits it to confirmed subscribers, and `enabled_for_paid_subscribers` ...
- `auditing_mode` (NewsletterAuditingMode): The auditing mode for your newsletter, which controls spam and abuse protection. See [the Firewall](https://docs.buttondown.com/firewall) for more information.
- `css` (string): Custom CSS styling applied to your newsletter emails. See [CSS customization](https://docs.buttondown.com/customizing-email-design#adding-custom-css) for more information.
- `custom_churn_email_body` (string): Custom body content for the email sent when a paid subscriber cancels. Supports template tags like `{{ subscriber.email }}` and `{{ newsletter.name }}`.
- `custom_churn_email_subject` (string): Custom subject line for the email sent when a paid subscriber cancels. Supports template tags like `{{ newsletter.name }}`.
- `custom_churn_email_template` (NewsletterEmailTemplate): The email template to use for churn emails. If not set, uses the newsletter's default template.
- `custom_email_template` (string): The identifier for a custom email template. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options.
- `custom_expired_trial_notification_body` (string): Custom body content for the email sent when a subscriber's free trial expires. Supports template tags.
- `custom_expired_trial_notification_subject` (string): Custom subject line for the email sent when a subscriber's free trial expires. Supports template tags.
- `custom_gift_subscription_email_body` (string): Custom body content for the email sent when someone receives a gift subscription. Supports template tags.
- `custom_gift_subscription_email_subject` (string): Custom subject line for the email sent when someone receives a gift subscription. Supports template tags.
- `custom_gift_unsubscription_email_body` (string): Custom body content for the email sent when a gift subscription ends. Supports template tags.
- `custom_gift_unsubscription_email_subject` (string): Custom subject line for the email sent when a gift subscription ends. Supports template tags.
- `custom_gift_unsubscription_email_template` (NewsletterEmailTemplate): The email template to use for gift unsubscription emails. If not set, uses the newsletter's default template.
- `custom_premium_confirmation_email_body` (string): Custom body content for the email sent when a subscriber upgrades to a paid plan. Supports template tags.
- `custom_premium_confirmation_email_subject` (string): Custom subject line for the email sent when a subscriber upgrades to a paid plan. Supports template tags.
- `custom_premium_confirmation_email_template` (NewsletterEmailTemplate): The email template to use for premium confirmation emails. If not set, uses the newsletter's default template.
- `custom_subscription_confirmation_email_subject` (string): Custom subject line for the double opt-in confirmation email sent to new subscribers. Supports template tags.
- `custom_subscription_confirmation_email_text` (string): Custom body content for the double opt-in confirmation email. Must contain `{{ confirmation_url }}` as an HTML or Markdown link.
- `custom_subscription_confirmation_email_template` (NewsletterEmailTemplate): The email template to use for subscription confirmation emails. If not set, uses the newsletter's default template.
- `custom_subscription_confirmation_reminder_email_subject` (string): Custom subject line for the reminder email sent to subscribers who haven't confirmed. Supports template tags.
- `custom_subscription_confirmation_reminder_email_text` (string): Custom body content for the reminder email sent to subscribers who haven't confirmed. Supports template tags.
- `custom_subscription_confirmed_email_subject` (string): Custom subject line for the email sent after a subscriber confirms their subscription. Supports template tags.
- `custom_subscription_confirmed_email_template` (NewsletterEmailTemplate): Set to `naked` to send `custom_subscription_confirmed_email_text` without Buttondown's layout. All other values, including null, use the standard layout.
- `custom_subscription_confirmed_email_text` (string): Custom body content for the email sent after a subscriber confirms their subscription. Supports template tags.
- `description` (string): A brief description of your newsletter, displayed on your public archive page and used for SEO.
- `domain` (string): The custom domain where your newsletter archives are hosted (e.g., 'newsletter.example.com'). See [custom domains](https://docs.buttondown.com/hosting-on-a-custom-domain) for setup instructions.
- `email_address` (string): The 'From' email address used when sending your newsletter. Must be verified before use.
- `email_domain` (string): The custom domain from which your newsletter emails are sent (e.g., 'mail.example.com'). See [sending domains](https://docs.buttondown.com/sending-from-a-custom-domain) for setup instructions.
- `enabled_features` (string[]): A list of features enabled for your newsletter. Common values include 'archives', 'portal', 'surveys', 'comments', 'paid_subscriptions', 'automations', 'webhooks', 'tracking', and 'referrals'.
- `footer` (string): HTML content displayed at the bottom of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `from_name` (string): The display name shown in the 'From' field of your emails (e.g., 'Jane from Acme Newsletter').
- `header` (string): HTML content displayed at the top of your newsletter emails. Supports [template tags](https://docs.buttondown.com/template-tags).
- `icon` (string): URL to your newsletter's icon image, used as a favicon and in various UI contexts.
- `icon_alt_text` (string): Alt text for the newsletter icon, used by screen readers and shown when the image cannot load.
- `image` (string): URL to your newsletter's header or branding image, displayed on archive pages and in social previews.
- `locale` (NewsletterLocale): The language/locale for your newsletter's UI elements (confirmation emails, unsubscribe pages, etc.). See [localization](https://docs.buttondown.com/localization) for supported locales.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `name` (string): The display name of your newsletter, shown to subscribers and on your archive page.
- `reply_to_address` (string): An alternative email address that receives replies to your newsletter emails, instead of the sending address.
- `socials` (SocialAccountSchema[]): A list of social media accounts linked to your newsletter, displayed on your archive page. Each entry has a `type`, `url`, and optional `label`.
- `subscription_confirmation_redirect_url` (string): A URL to redirect subscribers to after they confirm their subscription via double opt-in.
- `subscription_redirect_url` (string): A URL to redirect subscribers to immediately after they submit the subscription form (before confirmation).
- `template` (NewsletterEmailTemplate): The default email template for your newsletter. See [email templates](https://docs.buttondown.com/customizing-email-design#buttondowns-default-templates) for available options.
- `test_mode` (boolean): Whether test mode is enabled. When enabled, emails are not actually sent to subscribers, useful for testing automations and workflows.
- `theme_configuration` (object): Custom theme configuration (variables) for your newsletter. These can be referenced in your CSS and templates to maintain consistent styling.
- `timezone` (string): The timezone used for scheduling and displaying dates in your newsletter (e.g., 'America/New_York', 'Europe/London').
- `tint_color` (string): The accent color for your newsletter's emails, applied to links and buttons. Your archive's accent color is set separately, by its theme. Must be a valid hex color code.
- `username` (string): The unique URL-safe identifier for your newsletter, used in your archive URL (e.g., 'buttondown.com/username').
- `web_css` (string): Custom CSS styling applied to your newsletter's web presence (archive pages, subscription forms, etc.).

### Note
A private note attached to a subscriber or another object.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `body`* (string): The text content of the note.
- `model_type`* (string): The type of object this note is attached to (e.g., 'email', 'subscriber').
- `model_id`* (string): The UUID or TypeID of the object this note is attached to.
- `metadata`* (object): Additional metadata for the note.
- `source`* (string): The source of the note. If the note was created by a Buttondown admin, this will be 'admin'; otherwise, it will be 'user'.
- `user_id` (string): The ID of the user who wrote the note, or null for a note from Buttondown.
- `user` (User): 

### NoteInput
The request body for `POST /notes`.
- `body`* (string): The text content of the note.
- `model_type`* (string): The type of object this note is attached to (e.g., 'email', 'subscriber').
- `model_id`* (string): The UUID or TypeID of the object this note is attached to.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...

### NotePage
A page of `Note` results.
- `results`* (Note[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### Permissions
The access level a user has for each area of a newsletter.
- `subscriber` (AccessLevel): Access level for subscriber management. Default `"none"`.
- `email` (AccessLevel): Access level for email management. Default `"none"`.
- `sending` (AccessLevel): Access level for sending emails. Default `"none"`.
- `styling` (AccessLevel): Access level for newsletter styling. Default `"none"`.
- `administrivia` (AccessLevel): Access level for account administration. Default `"none"`.
- `automations` (AccessLevel): Access level for automation management. Default `"none"`.
- `surveys` (AccessLevel): Access level for survey management. Default `"none"`.
- `forms` (AccessLevel): Access level for form management. Default `"none"`.

### Price
A Stripe price that subscribers can pay for a paid subscription.
- `amount` (integer): The price amount in the smallest currency unit (e.g. cents).
- `cadence`* (string): The billing cadence for this price.
- `currency`* (string): The three-letter ISO currency code (e.g. 'usd').
- `description` (string): An optional human-readable description of the price.
- `maximum_amount` (integer): The maximum amount for pay-what-you-want prices.
- `minimum_amount` (integer): The minimum amount for pay-what-you-want prices.
- `product_id` (string): The ID of the Stripe product this price belongs to.
- `style`* (string): The pricing style: 'fixed', 'pay-what-you-want', or 'usage-based'.
- `suggested_amount` (integer): The suggested amount for pay-what-you-want prices.
- `id`* (string): The unique identifier of the price.
- `product` (Product): 

### PriceInput
The request body for `POST /prices`.
- `amount` (integer): The price amount in the smallest currency unit (e.g. cents).
- `cadence`* (string): The billing cadence for this price.
- `currency`* (string): The three-letter ISO currency code (e.g. 'usd').
- `description` (string): An optional human-readable description of the price.
- `maximum_amount` (integer): The maximum amount for pay-what-you-want prices.
- `minimum_amount` (integer): The minimum amount for pay-what-you-want prices.
- `product_id` (string): The ID of the Stripe product this price belongs to.
- `style`* (string): The pricing style: 'fixed', 'pay-what-you-want', or 'usage-based'.
- `suggested_amount` (integer): The suggested amount for pay-what-you-want prices.

### PricePage
A page of `Price` results.
- `results`* (Price[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### Product
A Stripe product that groups the prices of a paid subscription.
- `id`* (string): The unique identifier of the product.
- `product_id`* (string): The Stripe product ID.
- `name`* (string): The name of the product.
- `creation_date`* (string): The date the product was created in Stripe.
- `active`* (boolean): Whether the product is currently active.
- `default_price` (string): The ID of the default price for this product.

### ProxyToggle
A DNS provider's proxy setting, and the value that turns it off.
- `label`* (string): What the provider calls the proxy toggle in its record editor.
- `off_value`* (string): What the toggle reads when the record is not proxied, which Buttondown needs to verify it.
- `record_types`* (string[]): The record types the provider can proxy.

### PublicEmail
Public email schema for email search results.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `subject`* (string): The subject line of the email.
- `slug` (string): The slug used in the email's archive URL.
- `publish_date` (string): When the email was published.
- `description`* (string): A short description of the email.
- `absolute_url`* (string): The URL of the email in the archive.

### PublicEmailPage
A page of `PublicEmail` results.
- `results`* (PublicEmail[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### RecordEditor
Where and how to add a DNS record in a provider's dashboard.
- `dns_page_url`* (string): Link to the provider's DNS records page for this domain, or to its dashboard when the provider has no per-domain link.
- `location`* (string[]): The steps through the provider's dashboard to its record editor.
- `host_label`* (string): What the provider calls the host field in its record editor.
- `value_label`* (string): What the provider calls the value field in its record editor.
- `apex_host`* (string): What the provider expects in the host field for the root domain; empty means leave it blank.
- `proxy_toggle` (ProxyToggle): The provider's proxy toggle, when it has one that must be off for Buttondown's records.

### Render
An email rendered as HTML for a specific target.
- `content`* (string): The rendered HTML for the specified target format.

### RequirementRecord
A DNS record that a custom domain needs, and whether it is in place.
- `record_type`* (string): The DNS record type to create (e.g. `CNAME`, `TXT`, `MX`).
- `name`* (string): The host/name the DNS record should be created at.
- `is_valid`* (boolean): Whether the record is currently present and correct in DNS.
- `required_value`* (string): The value the DNS record must point to.
- `current_values`* (string[]): The values currently observed at this record, if any.
- `context`* (string): `manual` if the customer must create this record themselves; `managed` if Buttondown provisions it.
- `is_optional` (boolean): Whether the record is recommended rather than required; a missing optional record does not invalidate the domain. Default `false`.
- `is_outdated` (boolean): Whether this record works but points at a value other than `required_value`, so the customer should update it; recommended but not required. Always false when Buttondown manages the domain's DNS. Default `false`.

### Response
A subscriber's answer to a survey.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `answer`* (string): The answer given to the survey.
- `text`* (string): Optional text included by the subscriber with the response. Subscribers are only prompted to supply a text response if the `is_freeform_response_enabled` field is set to `true` on the survey.
- `survey_id`* (string): The ID of the survey this response was submitted to.
- `subscriber_id`* (string): The ID of the subscriber who submitted this response.
- `email_id` (string): The ID of the email where this response was submitted, if any.
- `automation_id` (string): The ID of the automation where this response was submitted, if any.
- `source` (string): For responses not tied to an email or automation, the origin the survey was answered from (e.g. a `transactional:*` template). Null otherwise.
- `subscriber` (Subscriber): 
- `survey` (Survey): 
- `email` (Email): 
- `automation` (Automation): 

### ResponseInput
The request body for `POST /survey_responses`.
- `subscriber_id`* (string): The subscriber who submitted the response.
- `survey_id`* (string): The survey being answered.
- `email_id`* (string): The email ID, automation ID, or arbitrary source string where the survey was answered.
- `answer`* (integer): The 1-based index of the selected answer in the survey's `answers` list.

### ResponsePage
A page of `Response` results.
- `results`* (Response[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### ResponseUpdateInput
The request body for `PATCH /survey_responses/{id}`.
- `text` (string): The text response to update. Only applicable if the survey has freeform responses enabled.

### Segment
A saved, reusable audience — a named set of subscriber filters that can be applied as the audience of an email.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `name`* (string): A human-readable name for the segment.
- `description`* (string): An optional free-form description of the segment, shown alongside its name when picking an email's audience.
- `filters`* (EmailFilterGroup): The tag- and metadata-based filter rules defining which subscribers belong to this segment.

### SegmentInput
Input schema for creating a new segment.
- `name`* (string): A human-readable name for the segment.
- `description` (string): An optional free-form description of the segment, shown alongside its name when picking an email's audience.
- `filters`* (EmailFilterGroup): The tag- and metadata-based filter rules defining which subscribers belong to this segment.

### SegmentPage
A page of `Segment` results.
- `results`* (Segment[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### SegmentUpdateInput
Input schema for updating an existing segment. All fields are optional.
- `name` (string): A human-readable name for the segment.
- `description` (string): An optional free-form description of the segment, shown alongside its name when picking an email's audience.
- `filters` (EmailFilterGroup): The tag- and metadata-based filter rules defining which subscribers belong to this segment.

### SendDraftInput
The request body for `POST /emails/{id}/send-draft`.
- `subscribers` (string[]): A list of subscriber ids to which to send the email.
- `recipients` (string[]): A list of email addresses to send the email to.

### SendingDomainRecord
A custom sending domain, its verification status, and the DNS records it needs.
- `id`* (string): The ESP-side identifier for the domain, when available.
- `domain`* (string): The custom sending domain being verified.
- `status`* (SendingDomainStatus): 
- `warnings`* ([]): Human-readable warnings about the domain's DNS setup (e.g. a record left proxied through Cloudflare).
- `requirements`* (RequirementRecord[]): The DNS records required for the domain, each with its current verification state.
- `existing_mail_provider` (string): The third-party mail provider already handling this domain's inbound mail, when detected; its MX record is then omitted from `requirements`.
- `detected_dns_provider` (ApexAliasProvider): 
- `checked_date` (string): When the record was last computed. Null until the first verification completes.
- `is_checking` (boolean): Whether a background re-verification is currently in flight. Clients poll while this is true. Default `false`.

### Snippet
Reusable content that emails can include by its identifier.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `identifier`* (string): A unique, newsletter-scoped slug used to reference the snippet inside email content (e.g. `{{ snippets.footer }}`). Must be unique per newsletter.
- `name`* (string): A human-readable name for the snippet, shown in the Buttondown UI.
- `content`* (string): The body of the snippet, substituted wherever the snippet is referenced. Interpreted according to `mode`.
- `mode`* (SnippetMode): The editor mode for the snippet, which controls how `content` is rendered: `fancy` (rich text, stored as HTML), `plaintext` (Markdown), or `naked` (raw HTML with no processing).
- `reference_count` (integer): The number of emails that currently reference this snippet. Default `0`.

### SnippetInput
The request body for `POST /snippets`.
- `identifier`* (string): A unique, newsletter-scoped slug used to reference the snippet inside email content (e.g. `{{ snippets.footer }}`). Must be unique per newsletter.
- `name`* (string): A human-readable name for the snippet, shown in the Buttondown UI.
- `content` (string): The body of the snippet, substituted wherever the snippet is referenced. Interpreted according to `mode`.
- `mode` (SnippetMode): The editor mode for the snippet, which controls how `content` is rendered: `fancy` (rich text, stored as HTML), `plaintext` (Markdown), or `naked` (raw HTML with no processing). Default `"fancy"`.

### SnippetPage
A page of `Snippet` results.
- `results`* (Snippet[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### SnippetUpdateInput
The request body for `PATCH /snippets/{id}`.
- `identifier` (string): A unique, newsletter-scoped slug used to reference the snippet inside email content (e.g. `{{ snippets.footer }}`). Must be unique per newsletter.
- `name` (string): A human-readable name for the snippet, shown in the Buttondown UI.
- `content` (string): The body of the snippet, substituted wherever the snippet is referenced. Interpreted according to `mode`.
- `mode` (SnippetMode): The editor mode for the snippet, which controls how `content` is rendered: `fancy` (rich text, stored as HTML), `plaintext` (Markdown), or `naked` (raw HTML with no processing).

### SocialAccountSchema
A social media profile linked from a newsletter.
- `type`* (SocialAccountType): The type of social media account.
- `url`* (string): The URL of the social media profile.
- `label` (string): An optional display label for the social media account.

### StripeCoupon
Coupons let you offer discounts to subscribers who pay for your newsletter. Buttondown's coupons are backed by Stripe, so each coupon maps to a coupon on your connected Stripe account. Use them to run promotions—for example, a percentage off a paid subscription.
- `coupon_id`* (string): The Stripe coupon ID (e.g. `coupon_...`).
- `percent_off` (string): The percentage discount applied by the coupon, if any.
- `amount_off` (integer): The fixed amount discount applied by the coupon, in the smallest currency unit (e.g. cents), if any.
- `name` (string): The display name of the coupon.

### StripeCouponPage
A page of `StripeCoupon` results.
- `results`* (StripeCoupon[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### StripeSubscription
A subscriber's paid subscription in Stripe.
- `subscription_id`* (string): The Stripe subscription ID (e.g. `sub_...`).
- `url`* (string): A deep link to the subscription in the Stripe dashboard.
- `creation_date`* (string): The date and time at which the object was first created.
- `ending_date` (string): When the subscription ended, or null if still active.
- `amount` (integer): The subscription amount in the smallest currency unit (e.g. cents). Null for tiered-pricing plans.
- `currency`* (string): The three-letter ISO currency code (e.g. `usd`).
- `cadence`* (string): The billing cadence (e.g. `month`, `year`).
- `status`* (string): The Stripe subscription status (e.g. `active`, `canceled`, `past_due`).
- `application_fee_percent` (number): The application fee percent for the subscription.
- `source` (string): Buttondown attempts to detect the source of a subscription, but this is not always possible.
- `product` (string): The name of the product which the subscriber is subscribed to. (You can override this by setting the `buttondown_template_facing_id` metadata on the product in Stripe.)

### StripeSubscriptionPage
A page of `StripeSubscription` results.
- `results`* (StripeSubscription[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### Subscriber
Subscribers are the main way you collect email addresses and recipients on Buttondown. They're what you see on your [subscribers page](https://buttondown.com/subscribers).
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `avatar_url` (string): URL of the subscriber's avatar image (e.g. a Gravatar URL), if available.
- `bounce_date` (string): The date of the subscriber's most recent bounce event. May be set even if the subscriber has not yet been marked as undeliverable.
- `bounce_reason` (SubscriberUndeliverabilityReason): The reason of the subscriber's most recent bounce event. May be set even if the subscriber has not yet been marked as undeliverable.
- `churn_date` (string): When the subscriber cancelled their paid subscription, if applicable.
- `commenting_disabled` (boolean): Whether this subscriber is prevented from commenting. Default `false`.
- `country` (string): The ISO 3166-1 alpha-2 country code inferred from the subscriber's IP address at signup, if available.
- `email_address`* (string): The email address of the subscriber.
- `gift_subscription_end_date` (string): When the subscriber's gift subscription expires, if applicable.
- `gift_subscription_message` (string): A custom message that was sent to the subscriber when the gift subscription was created.
- `ip_address` (string): The IP address recorded when the subscriber signed up, if available.
- `last_click_date` (string): When the subscriber most recently clicked a link in an email.
- `last_open_date` (string): When the subscriber most recently opened an email.
- `last_reply_date` (string): When the subscriber most recently replied to an email, excluding autoresponders, bounces, and unsubscription requests.
- `delivered_count` (integer): The number of distinct emails — both broadcasts and automation sends — delivered to this subscriber. Cached and refreshed periodically, so it may lag recent activity.
- `open_count` (integer): The subscriber's open count.
- `clicked_count` (integer): The subscriber's clicked count.
- `open_rate` (number): The subscriber's open rate, computed from engagement counts. Null if delivered_count is 0 or null.
- `click_rate` (number): The subscriber's click rate, computed from engagement counts. Null if delivered_count is 0 or null.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `notes` (string): Any notes you want to attach to the subscriber. These are not publicly visible.
- `purchased_by` (string): The email address of the individual who purchased this subscription on behalf of the subscriber.
- `purchased_message` (string): A custom message that was sent to the subscriber when the subscription was purchased on behalf of the subscriber.
- `referral_code`* (string): The subscriber's unique referral code, used to attribute referred signups.
- `referrer_url` (string): The URL the subscriber was referred from (e.g. where they submitted the subscription form).
- `risk_score` (number): The risk score of the subscriber. Positive numbers represent a higher risk; negative numbers represent a lower risk.
- `secondary_id`* (integer): A human-readable sequential identifier, unique within the newsletter.
- `source`* (SubscriberSource): Where the subscriber signed up from (e.g. `api`, `import`, `form`).
- `stripe_coupon` (StripeCoupon): The Stripe coupon applied to the subscriber's paid subscription, if any.
- `stripe_customer_id` (string): The Stripe customer ID associated with the subscriber, if any.
- `subscriber_import_id` (string): The ID of the [subscriber import](https://docs.buttondown.com/importing-subscribers) that created this subscriber, if any.
- `tags`* (string[]): A list of [tag](https://docs.buttondown.com/api-tags-introduction) names applied to the subscriber. Tags that don't already exist will be created, which requires a plan that includes tags (Basic or higher).
- `transitions` (Transition[]): The history of subscriber type transitions (e.g. `regular` → `premium`).
- `email_transitions` (EmailTransition[]): The history of email address changes for this subscriber.
- `form_id` (string): The ID of the [registration form](https://docs.buttondown.com/registration-forms) the subscriber signed up through, if any.
- `firewall_reasons` (FirewallReason[]): Information collected by Buttondown's firewall about this subscriber. See [the firewall](https://docs.buttondown.com/firewall) for more information.
- `type`* (SubscriberType): The subscriber's lifecycle state. One of: `blocked` (blocked by the newsletter), `churned` (previously paid, subscription ended), `churning` (paying but won't renew), `complained` (marked an email as spam), `gifted` (...
- `undeliverability_date` (string): When the subscriber was marked as undeliverable, if applicable.
- `undeliverability_reason` (SubscriberUndeliverabilityReason): The reason the subscriber is undeliverable. (Only populated for undeliverable subscribers.)
- `unsubscription_date` (string): When the subscriber unsubscribed, if applicable.
- `unsubscription_reason` (string): Free-text reason the subscriber unsubscribed, if provided.
- `upgrade_date` (string): When the subscriber upgraded to a paid subscription, if applicable.
- `utm_campaign`* (string): The UTM campaign the subscriber was attributed to at signup.
- `utm_medium`* (string): The UTM medium the subscriber was attributed to at signup.
- `utm_source`* (string): The UTM source the subscriber was attributed to at signup.
- `stripe_customer` (object): If expanded, the Stripe customer associated with this subscriber.
- `stripe_subscription` (object): If expanded, the Stripe subscription backing this subscriber's paid subscription.

### SubscriberInput
The request body for `POST /subscribers`.
- `email_address`* (string): The email address of the subscriber.
- `notes` (string): Any notes you want to attach to the subscriber. These are not publicly visible.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `tags` (string[]): A list of [tag](https://docs.buttondown.com/api-tags-introduction) names applied to the subscriber. Tags that don't already exist will be created, which requires a plan that includes tags (Basic or higher).
- `referrer_url` (string): The URL the subscriber was referred from (e.g. where they submitted the subscription form).
- `utm_campaign` (string): The UTM campaign the subscriber was attributed to at signup.
- `utm_medium` (string): The UTM medium the subscriber was attributed to at signup.
- `utm_source` (string): The UTM source the subscriber was attributed to at signup.
- `referring_subscriber_id` (string): The ID of the subscriber that referred this subscriber.
- `type` (SubscriberType): The subscriber's lifecycle state. One of: `blocked` (blocked by the newsletter), `churned` (previously paid, subscription ended), `churning` (paying but won't renew), `complained` (marked an email as spam), `gifted` (...
- `ip_address` (string): The IP address of the subscriber. If provided, we will use this IP address to determine the subscriber's location and validate their legitimacy.

### SubscriberPage
A page of `Subscriber` results.
- `results`* (Subscriber[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### SubscriberUpdateInput
The request body for `PATCH /subscribers/{id_or_email}`.
- `commenting_disabled` (boolean): Whether this subscriber is prevented from commenting.
- `email_address` (string): The email address of the subscriber.
- `notes` (string): Any notes you want to attach to the subscriber. These are not publicly visible.
- `metadata` (object): A structured key-value blob that you can use to store arbitrary data on the object. Metadata can be nested — you can store objects and arrays within your metadata. (You can [read more about metadata.](https://docs.but...
- `tags` (string[]): A list of [tag](https://docs.buttondown.com/api-tags-introduction) names applied to the subscriber. Tags that don't already exist will be created, which requires a plan that includes tags (Basic or higher).
- `referrer_url` (string): The URL the subscriber was referred from (e.g. where they submitted the subscription form).
- `type` (SubscriberType): The subscriber's lifecycle state. One of: `blocked` (blocked by the newsletter), `churned` (previously paid, subscription ended), `churning` (paying but won't renew), `complained` (marked an email as spam), `gifted` (...
- `unsubscription_reason` (string): Free-text reason the subscriber unsubscribed, if provided.
- `email_which_prompted_unsubscription_id` (string): The ID of the email that prompted the subscriber to unsubscribe, if any.

### Survey
Surveys let you ask your subscribers a question—and personalize future emails based on their answers. You can attach a survey to any email and read back the responses via the API.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `identifier`* (string): A newsletter-scoped slug used to reference this survey when embedding it in emails.
- `question`* (string): The survey question shown to subscribers.
- `response_count`* (integer): The total number of responses this survey has received.
- `answers`* (string[]): The list of pre-defined answer choices. Order is preserved unless `randomize_answers` is true.
- `notes`* (string): Internal notes about the survey. Not shown to subscribers.
- `randomize_answers`* (boolean): If true, the order of `answers` is shuffled each time the survey is rendered.
- `response_cadence`* (SurveyResponseCadence): How often a given subscriber can respond — e.g. `once` (single response per subscriber) or `unlimited`.
- `status`* (SurveyStatus): The lifecycle status of the survey (e.g. `active`, `archived`).
- `is_freeform_response_enabled`* (boolean): If true, subscribers can provide a freeform text response in addition to (or instead of) picking from `answers`.
- `input_type`* (SurveyInputType): The UI control used to collect responses (e.g. `radio`, `checkbox`).

### SurveyInput
The request body for `POST /surveys`.
- `identifier`* (string): A newsletter-scoped slug used to reference this survey when embedding it in emails.
- `question`* (string): The survey question shown to subscribers.
- `answers`* (string[]): The list of pre-defined answer choices. Order is preserved unless `randomize_answers` is true.
- `notes` (string): Internal notes about the survey. Not shown to subscribers.
- `response_cadence` (SurveyResponseCadence): How often a given subscriber can respond — e.g. `once` (single response per subscriber) or `unlimited`. Default `"once"`.
- `is_freeform_response_enabled` (boolean): If true, subscribers can provide a freeform text response in addition to (or instead of) picking from `answers`. Default `false`.
- `input_type` (SurveyInputType): The UI control used to collect responses (e.g. `radio`, `checkbox`). Default `"radio"`.
- `randomize_answers` (boolean): If true, the order of `answers` is shuffled each time the survey is rendered. Default `false`.

### SurveyPage
A page of `Survey` results.
- `results`* (Survey[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### SurveyUpdateInput
The request body for `PATCH /surveys/{id}`.
- `notes` (string): Internal notes about the survey. Not shown to subscribers.
- `answers` (string[]): The list of pre-defined answer choices. Order is preserved unless `randomize_answers` is true.
- `response_cadence` (SurveyResponseCadence): How often a given subscriber can respond — e.g. `once` (single response per subscriber) or `unlimited`.
- `status` (SurveyStatus): The lifecycle status of the survey (e.g. `active`, `archived`).
- `is_freeform_response_enabled` (boolean): If true, subscribers can provide a freeform text response in addition to (or instead of) picking from `answers`. Default `false`.
- `input_type` (SurveyInputType): The UI control used to collect responses (e.g. `radio`, `checkbox`).
- `randomize_answers` (boolean): If true, the order of `answers` is shuffled each time the survey is rendered.

### Tag
Tags are a way to organize your subscribers. You can create, update, and delete tags via the API. You can also list all tags for a given newsletter.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `name`* (string): The name of the tag.
- `color`* (string): The hex color code associated with the tag.
- `description` (string): An internal description of the tag, only visible to the newsletter author.
- `public_description` (string): A public-facing description of the tag, visible to subscribers in the subscriber portal.
- `subscriber_editable`* (boolean): If true, subscribers can add or remove this tag from their own profile via the subscriber portal.
- `secondary_id`* (integer): The secondary ID of the tag, used as a human-readable numeric identifier.

### TagAnalytics
Analytics data associated with a given tag.
- `created_subscribers`* (integer): The number of subscribers who have been created with this tag.
- `click_rate`* (number): The click rate of emails sent to subscribers with this tag.
- `open_rate`* (number): The open rate of emails sent to subscribers with this tag.

### TagInput
Input schema for creating a new tag.
- `name`* (string): The name of the tag.
- `color`* (string): The hex color code associated with the tag.
- `description` (string): An internal description of the tag, only visible to the newsletter author.
- `public_description` (string): A public-facing description of the tag, visible to subscribers in the subscriber portal.
- `subscriber_editable` (boolean): If true, subscribers can add or remove this tag from their own profile via the subscriber portal. Default `false`.

### TagPage
A page of `Tag` results.
- `results`* (Tag[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### TagUpdateInput
Input schema for updating an existing tag. All fields are optional.
- `name` (string): The name of the tag.
- `color` (string): The hex color code associated with the tag.
- `description` (string): An internal description of the tag, only visible to the newsletter author.
- `public_description` (string): A public-facing description of the tag, visible to subscribers in the subscriber portal.
- `secondary_id` (integer): The secondary ID of the tag, used as a human-readable numeric identifier.
- `subscriber_editable` (boolean): If true, subscribers can add or remove this tag from their own profile via the subscriber portal.

### TimingInput
Request payload controls for when an automation action executes.
- `time`* (string): Whether the action should execute immediately or after a delay.
- `delay` (DelayInput): The delay configuration. Required when `time` is `delay`; null when `time` is `immediate`.

### Transition
A change to a subscriber's type.
- `date`* (string): When the subscriber transitioned to `type`.
- `type`* (SubscriberType): The subscriber type the subscriber transitioned to at `date`.

### UpdateImportInput
The request body for `PATCH /imports/{id}`.
- `label` (string): An optional label for the import.
- `metadata` (object): Metadata about the import, such as detected column mappings.
- `source` (ImportSource): Override the detected source. Only allowed before the import starts; set to 'custom' to have the import read the column mappings in `metadata` instead of the detected source's own column knowledge.
- `status` (string): The status of the import. Set to 'in_progress' to begin executing the import.

### User
A person who can access a newsletter, and their permissions.
- `permissions`* (Permissions): 
- `email_address`* (string): The email address of the user.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status`* (InvitationStatus): The status of the user's invitation (e.g. `pending`, `accepted`).
- `last_logged_in` (string): When the user last logged in, or null if they haven't accepted the invitation.

### UserInput
The request body for `POST /users`.
- `permissions`* (Permissions): 
- `email_address`* (string): The email address of the user.

### UserPage
A page of `User` results.
- `results`* (User[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### UserUpdateInput
The request body for `PATCH /users/{id}`.
- `permissions`* (Permissions): 

### Webhook
Webhooks are used to notify external services of events that occur in the system. For example, when a newsletter is sent, a webhook can be used to notify an external service that the newsletter has been sent.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status`* (WebhookStatus): Whether the webhook is enabled or not.
- `event_types`* (ExternalEventType[]): The types of event for which the webhook will be triggered.
- `url`* (string): The URL to which the webhook will send POST requests.
- `description` (string): An optional description of the webhook, for reference.
- `signing_key` (string): Optional HMAC signing key for webhook verification. When set, webhook requests will include an X-Buttondown-Signature header with sha256=<signature>.

### WebhookAttemptOutput
One attempt to deliver an event to a webhook.
- `id`* (string): A unique TypeID associated with the object.
- `creation_date`* (string): The date and time at which the object was first created.
- `status`* (string): The status of the webhook attempt.
- `event_type` (string): The type of the event that triggered the attempt.
- `error_message` (string): The failure reason, if the attempt failed. Includes the response status code and a snippet of the response body when the endpoint returned a non-2xx response.
- `attempt_count` (integer): The number of times this attempt has been retried. Default `0`.
- `completion_date` (string): When the attempt finished, if it has.
- `duration_ms` (integer): How long the HTTP request took, in milliseconds.

### WebhookAttemptOutputPage
A page of `WebhookAttemptOutput` results.
- `results`* (WebhookAttemptOutput[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.

### WebhookInput
The request body for `POST /webhooks`.
- `status` (WebhookStatus): Whether the webhook is enabled or not. Default `"enabled"`.
- `event_types`* (ExternalEventType[]): The types of event for which the webhook will be triggered.
- `url`* (string): The URL to which the webhook will send POST requests.
- `description` (string): An optional description of the webhook, for reference.
- `signing_key` (string): Optional HMAC signing key for webhook verification. When set, webhook requests will include an X-Buttondown-Signature header with sha256=<signature>.

### WebhookPage
A page of `Webhook` results.
- `results`* (Webhook[]): The list of results for this page.
- `next` (string): The URL to the next page of results, if any.
- `previous` (string): The URL to the previous page of results, if any.
- `count`* (integer): The total number of results across all pages.
