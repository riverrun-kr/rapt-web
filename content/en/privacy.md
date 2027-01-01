# Privacy Policy

> Effective {{POLICY_FROM}} · Last revised {{REVISED}}
>
> This English text is provided for the reader's convenience. The [Korean version](/privacy/) is the governing text.

> **Notice of revision**: This policy takes effect on {{POLICY_FROM_TEXT}}, for Rapt 1.3. Until the day before, the version effective November 21, 2026 applies. There are five changes, below. Earlier versions are available on request at support@rapt.kr.
>
> **Posting to Threads** (throughout): This feature was removed in Rapt 1.3. Information related to Threads is processed only while you use version 1.2.1 or earlier, and the policy now says so. When you update to 1.3, the app deletes the connection information stored on your device.
>
> **Saving as an image** (sections 3 and 5): Saving your writing as an image to Photos, a file or another app is now listed. Images are made on your device, and none of this passes through the operator's servers.
>
> **How long the spell-checking service keeps error records** (section 3): From January 4, 2027, Baikal AI, which provides Korean spell checking, keeps the body of a failed request for up to 30 days instead of three years. The policy now says so.
>
> **How many times the website is opened** (sections 1, 4, 5 and 9): To see how well its promotion works, the operator counts how many times pages on rapt.kr are opened. Only daily totals are kept, no cookies are used, and visitors are not identified. This part takes effect on {{VISITS_FROM_TEXT}}, and nothing is counted before then. Nothing changes in the app.
>
> **Appearance** (section 9): You can now choose how the website looks. If you choose Light or Dark, only that choice is stored in your browser, and it is not sent to the operator. This part takes effect on {{MODE_FROM_TEXT}}.

카인드닷츠 (KIND_DOTS, the &ldquo;operator&rdquo;) runs the Rapt app and the website rapt.kr, and handles your personal information as set out below.

## 1. Personal Information We Process

Rapt has no sign-up or sign-in, and contains no advertising or analytics SDK and no crash-reporting tool. What you write is stored on your devices and in your iCloud (section 2). The personal information the operator processes is limited to the following.

- **Email inquiries**: The email address you write from and the content of your inquiry (including attachments). Purpose: replying, and handling complaints and disputes. Legal basis: steps taken at the data subject's request (Personal Information Protection Act, Article 15(1)4). Retention: three years from the day the inquiry is resolved.
- **Spell-check relay**: The Korean text you ask to check and your connecting IP address. Purpose: providing the spell check. Legal basis: the same provision. Retention: not stored.
- **Threads connection relay (version 1.2.1 and earlier)**: The authorization code and access token Threads issues, your Threads user ID, and your connecting IP address. Purpose: exchanging the access token. Legal basis: the same provision. Retention: not stored.
- **Abuse prevention**: A value made by converting your connecting IP address with a secret key only the operator holds, the number of words sent that day, and the number of requests in one minute. Purpose: preventing excessive use and automated abuse. Legal basis: the operator's legitimate interests (the same Act, Article 15(1)6). Retention: the daily count until midnight Korea time; the per-minute counts for one to two minutes.
- **Website page opens**: The address of the page you open, the name of the site you came from, and your connecting IP address. Purpose: seeing how well promotion works. Legal basis: the operator's legitimate interests (the same provision). Retention: not stored; only daily totals remain (section 9).

Without the key, the value used for abuse prevention cannot be turned back into the original address, and the operator neither turns it back nor links it across days. Separately, Cloudflare's rate-limiting feature counts spell-check requests, and Threads connection requests from version 1.2.1 and earlier, per connecting IP address for one minute, and that count disappears after one minute.

Beyond this, the relay server keeps daily totals of requests and words by feature and result. These totals contain nothing that identifies you (no IP address, account or device information) and none of your writing.

In the App Store privacy label, &ldquo;Identifiers › Device ID&rdquo; refers to the converted address value above, and &ldquo;Usage Data › Product Interaction&rdquo; refers to the usage counts and the daily totals. &ldquo;User Content › Other User Content&rdquo; refers to the body of a check request that the spell-checking service in section 3 may keep to diagnose errors. None of this is linked to you.

## 2. Storage of What You Write

Your notes and drafts in Rapt, and the information that goes with a draft (its status and, if you posted it to Threads with version 1.2.1 or earlier, where it was split and its posting record), are stored on your device and **synced, through your own Apple iCloud account, to your other devices signed in to that same account.** Apple keeps and protects what is stored in iCloud, and Apple's privacy policy applies.

The operator has no server that stores your writing, and cannot access your writing, including what is in iCloud. Your writing leaves your devices and iCloud only when you yourself run one of the features in section 3.

## 3. Information That Leaves Only When You Run a Feature

**Spell checking**: The Korean text you ask to check is sent through the operator's relay server to the spell-checking service of Baikal AI, Inc. (bareun.ai). The relay server only forwards the text and does not store it, and the operator does not read it. Requests sent to Baikal AI carry nothing that identifies you (no IP address, device or account). Baikal AI's rule is not to keep the content of check requests, but from November 12, 2026 it may keep the body of a failed request in its error logs to diagnose the fault. It deletes that body within 30 days of recording it. The 30-day limit applies from January 4, 2027; until the day before, the limit is three years (Baikal AI terms of use, Article 9 and supplementary provisions). The relay server exists so that the access key the check requires never has to sit inside the app. Spell checking of text that is not in Korean happens on your device, and that text does not leave the device.

**Connecting a Threads account (version 1.2.1 and earlier)**: When you connect an account, the step that exchanges the authorization code Threads issues for an access token passes through the operator's relay server, so that the secret key this exchange requires never has to sit inside the app. The relay server only forwards the code and the token; it does not store them.

**What Rapt receives from Threads (version 1.2.1 and earlier)**: When you connect an account, Rapt receives your Threads user ID, your username and an access token (valid for up to 60 days; the app renews it itself) and stores them in this device's keychain. When you post, the post IDs, link, posting time, the Threads user ID of the account that posted, where the piece was split, and a summary value that tells whether the writing changed after posting (it cannot be turned back into the text) are stored with that piece of writing on your device and in iCloud, so that a stopped post is never continued from a different account. For pieces posted with version 1.0, the text as posted is also kept until you first edit or proofread that piece. Tapping &ldquo;Disconnect Account&rdquo; in the app, or updating to 1.3 and opening it, deletes the keychain information. The posting record attached to a piece stays with that piece in 1.3 and is deleted when you permanently delete that piece from the trash. For how to do this, see [Data Deletion](/en/data-deletion/).

**Posting to Threads (version 1.2.1 and earlier)**: When you post, your draft is sent directly from the app to Threads (Meta) and posted to your account. A long draft is split at the places you confirm and posted as several posts in one thread. This is a posting action you intended, and Threads (Meta) policy governs posted content. Posting does not pass through the relay server.

**Copying, sending to another app, saving to a file, saving as an image**: Your writing, or an image of it, goes where you choose: the clipboard, another app, a file or Photos. Images are made on your device. When you save to Photos, the app only adds the new image and never sees the photos you already have. None of this passes through the operator's servers, and the policies of the place you move it to apply there.

## 4. Outsourced Processing

The operator entrusts the processing of personal information to the companies below. These companies must not use the information beyond the work entrusted to them, and the operator manages and supervises them, through each company's terms and data-processing conditions and its service settings, to the same level of protection as this policy.

- Gabia Inc.: keeping email inquiries (Hiworks)
- Cloudflare, Inc.: running the relay server and the website's counting server, and keeping their records (Cloudflare Workers, Pages, D1). See section 5 for transfers outside Korea
- Baikal AI, Inc.: Korean spell checking (bareun.ai)

## 5. Transfer Outside Korea

When you run a spell check, or connect a Threads account in version 1.2.1 or earlier, the information below is transferred to Cloudflare, which runs the relay server.

- Legal basis: outsourcing and storage needed to provide the feature you asked for (Personal Information Protection Act, Article 28-8(1)3, disclosed in this policy)
- Recipient: Cloudflare, Inc. (privacyquestions@cloudflare.com)
- Countries: requests are processed mainly in the United States (and may be processed at Cloudflare data centers in other countries, depending on the network route); records are kept in the Asia-Pacific region of Cloudflare D1
- Items: the text you ask to check; the Threads authorization code, access token and user ID (version 1.2.1 and earlier); your connecting IP address; the converted address value with word and request counts
- When and how: sent over an encrypted network connection (HTTPS) each time you use one of these features
- Purpose and retention: running the relay server and preventing abuse. Text, codes, tokens and IP addresses disappear as soon as they are processed; the converted value is kept only for the period in section 6
- How to refuse, and the effect: if you do not use Korean spell checking, or Threads account connection in version 1.2.1 and earlier, nothing is transferred. Only those features become unavailable; writing, copying, spell checking of text not in Korean, sending to another app, saving to a file and saving as an image all keep working.

When you open a page on the website, the address of that page, the name of the site you came from and your connecting IP address reach Cloudflare over an encrypted connection (HTTPS). The recipient and countries are the same as above. The purpose is counting page opens, and the information disappears as soon as it has been added to the total. If you turn off JavaScript in your browser, nothing is sent, and the website still works.

## 6. Retention and Destruction

- Email inquiries: kept for three years from the day the inquiry is resolved, then permanently deleted from the mailbox and its trash. Once payments are introduced, records of complaints and disputes must be kept for three years under Korea's Act on the Consumer Protection in Electronic Commerce, so all inquiry records follow the same period.
- Abuse-prevention records: a cleanup job that runs every minute deletes the daily count from the database after midnight Korea time, and the per-minute counts within one to two minutes. Deleted records stay in the Cloudflare database's recovery feature for up to 30 days and then disappear.
- The operator keeps no other personal information, and makes no paper documents.

## 7. Security Measures

- All communication among the app, the relay server and outside services is encrypted with HTTPS.
- The spell-checking key, the Threads app secret and the address-conversion key are not in the app; they sit only in the relay server's secret store.
- The relay server runs with request logging turned off, and does not store text, tokens or IP addresses.
- The Threads access token received in version 1.2.1 and earlier is stored only in your device's keychain (this device only), and is deleted when you update to 1.3 and open the app.
- Administrative access to the relay server and the mailbox is held by one person, the operator.

## 8. Disclosure to Third Parties

The operator does not provide or sell your personal information to third parties. The outsourcing in section 4, and the sending to other apps (and, in version 1.2.1 and earlier, posting to Threads) that you run yourself, are not third-party disclosure.

**Requests from public authorities**: The operator does not keep users' writing or account information, so there is little to provide even if a law enforcement agency or another public authority requests user information. If such a request arrives, the operator first checks that it rests on a legal basis and follows the required procedure (such as a warrant). If it lacks a basis or appears unlawful, the operator declines it or challenges it through the procedures the law provides. When a request must be complied with, the operator provides only the minimum necessary within its scope, and keeps a record of the requesting authority, the request, its legal basis, and the operator's response.

## 9. Cookies and Automatic Collection

The Rapt app uses no cookies, analytics tools or similar automatic collection.

On the website (rapt.kr), the operator counts how many times pages are opened, to see how well its promotion works. When you open a page, the address of that page and the name of the site you came from are sent to the operator's counting server (Cloudflare). The server uses them only to add one to a daily total for that page and kind of source (such as Threads, Google or a typed address). No record of an individual visit is kept.

The website uses no cookies, and the operator cannot tell whether the same person has come back. If you choose Light or Dark under Appearance, only that choice is stored in your browser. It is not sent to the operator, and it is deleted when you go back to System. Your IP address reaches Cloudflare as part of the connection, but the operator neither looks at it nor stores it. If you turn off JavaScript in your browser, your visit is not counted.

The website is served by GitHub Pages (GitHub, Inc., United States), and GitHub may record visitors' IP addresses for service security. The operator does not receive those records.

## 10. Processing Through the Apple Platform

Rapt is distributed through the Apple App Store. Apple's privacy policy separately governs any processing that occurs when you download, pay for (should payments be introduced later), or update the app through the App Store, and that processing is outside the operator's control.

## 11. Children's Personal Information

Rapt does not ask your age and does not separately collect personal information from children. If a child under 14 writes to us by email, the information is processed only as far as needed to reply.

## 12. Your Rights and How to Exercise Them

You (or your legal representative or an authorized agent) may at any time ask to see, correct or delete, or stop the processing of, the personal information the operator processes about you. Write to support@rapt.kr and you will hear the result within 10 days; if the law requires refusal, you will be told why. All the operator keeps per user is email inquiry records, and the converted address value that is deleted automatically at midnight Korea time.

You can delete writing stored in the app yourself. **Content synced to iCloud remains in iCloud after the app is deleted. It stays visible on your other devices signed in to the same account, and it comes back if you reinstall the app.** The steps for removing everything are in [Data Deletion](/en/data-deletion/).

## 13. Remedies

If you need advice or a remedy for an infringement of your personal information, you can contact the agencies below.

- Personal Information Dispute Mediation Committee: 1833-6972 (www.kopico.go.kr)
- Personal Information Infringement Report Center: 118 (privacy.kisa.or.kr)
- Supreme Prosecutors' Office: 1301 (www.spo.go.kr)
- National Police Agency: 182 (ecrm.police.go.kr)

## 14. Changes to This Policy

This policy is updated when the service or the way data is handled changes, and the changes and their effective date are posted on this page. Changes that are unfavorable to users or otherwise significant are posted at least seven days before they take effect and are also announced in the app's update notes. Earlier versions are available on request at support@rapt.kr.

## 15. Privacy Officer

For privacy inquiries, complaints and remedies, please contact:

- Privacy officer: 김재민
- Email: support@rapt.kr
