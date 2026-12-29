# Write instructions people can act on

Use this guide for English product copy and help articles. The examples describe a fictional event planner. Check the actual labels, permissions and behavior before using any of the wording in a product.

## Find the decision hidden in the engineering note

**Source note** — “Dispatch resolves the selected audience at enqueue time. Filter changes persist selection across views.”

**Before** — “Apply your preferred filters and proceed with invitation dispatch.”

**After** — “Changing the filter keeps guests you’ve already selected. Check **Selected guests** before you send. The app queues invitations for everyone on that list, including guests hidden by the filter.”

“Everyone on that list will get an invitation” sounds friendlier but promises delivery. The note establishes only who goes into the queue. Use the product’s own term for the queue if readers will see it again.

Try a concrete counterexample. Select four guests, then filter the list until only two are visible. Would someone following the instructions expect two invitations or four? Put the answer where they can still change it.

## Turn a feature description into a help article

**Before** — “Invitation management supports bulk operations and status tracking.”

**After**

> ### Invite guests to an event
>
> Only event organizers can send invitations.
>
> 1. Open **Guests** in your event.
> 2. Select the guests you want to invite.
> 3. Open **Selected guests**. Changing the filter keeps earlier selections.
> 4. Remove anyone you want to leave out.
> 5. Select **Send invitations** once.
>
> In **Invitation history**, look for the event name, the time you sent the request and the guest count. **Queued** means the app has your request. **Sent** means the invitations have gone out. To see who has accepted, open **RSVPs**.

The task determines the finish line. For “Find out who’s coming,” start at **RSVPs**. A reader searching for “I clicked Send twice” needs a way to check for duplicates before doing anything else.

## Choose the message the evidence supports

Keep internal diagnostics in the editing notes. A support reference belongs in the message only if the reader can use it. Here, the app assigns a reference before submission and offers a way to resend individual failures.

| What the app knows | Before | After |
| --- | --- | --- |
| Lee’s missing email address blocked the entire list. | Recipient validation failed. | No invitations went out. Add an email address for Lee, then select **Send invitations**. |
| It accepted the request. Sending is still pending. | Success! | 4 invitations queued. Track them in **Invitation history**. |
| Three went out. Lee’s failed because the address was invalid. | Some records failed. Retry batch? | 3 of 4 invitations sent. Correct Lee’s email address, then select **Resend to Lee**. |
| The app submitted the request and lost the response. | Send failed. Try again. | We can’t confirm whether your invitations went out. Don’t send them again yet. Check **Invitation history**. |

For the last row, give the help article a heading readers can recognize, such as **“My invitations aren’t in Invitation history.”** If updates can lag, an empty list still leaves the outcome open. A useful next line would be “If you still can’t find the request, contact support and quote reference INV-42 so they can check it before you resend.” Never invent a waiting period, a lookup service or a guarantee that a second attempt is safe.

## Check the copy without the surrounding explanation

Read the button by itself. **Review invitations** promises another decision. **Send invitations** commits the reader. In an existing help article, quote the live label exactly. If the button says **Continue** and sends immediately, write “Select **Continue** to send the invitations now” and flag the label separately for the product team.

Then read the first line of each status message alone. Could the same evidence support the opposite outcome? A lost reply fits both “the app sent all four” and “the request never reached the server.” Keep that uncertainty visible even in a shortened notification.

## Method credits

Adapted from SkillMedev’s [Help Documentation](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/help-documentation/SKILL.md) and [Error Message Writer](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/error-message-writer/SKILL.md) (MIT). The task structure, symptom headings and separation of diagnostics from recovery come from those guides. The invitation examples, hidden-selection test and checks for uncertain outcomes are original.

Licences and attribution · [SkillMedev · MIT](../THIRD_PARTY_LICENSES/SkillMedev--skills.txt)
