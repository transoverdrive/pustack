# Purchase and payment

This document is a set of recommendations. It is not a hard gate or a principle: do not record a `FAIL` or a required finding only because something does not match it; record a non-blocking finding at most. If the product decided otherwise, follow that decision and do not raise a finding. Sentences written as plain statements are recommendations too. The criteria in other documents this one points to are not weakened, and breaches of them are judged by those documents.

Applies only to screens for paid purchases: price display, cart, order form, payment, payment result, subscription, and order cancellation and refund. It does not apply to screens that show amounts but do not lead to payment, such as billing history or sales figures. If there are input fields, read `form.md` too. Prices, discount conditions, which payment methods to offer, and refund conditions are product decisions, so do not set them anew on the screen. This document does not judge whether a screen meets the law, store rules, or the contract with the payment provider. List what needs checking as open, ask the owner to confirm it, and go on with the screen work.

## Price and order details

- **The first price shown:** from the first screen where a price appears, such as a product list or search results, show the amount with every unavoidable cost added. For a cost that cannot be added to the price of a single product because it depends on what is bought together or on the address, such as shipping, say next to the price what is added and how much. If the amount is not known yet, give the reason.
- **Discounted price:** showing the price anyone gets large, and putting the condition next to any price that needs a particular card or coupon, is recommended.
- **Cart:** let the user change the quantity with plus and minus buttons, and for products often bought in large numbers, offer direct entry too. The total changes right away when the quantity or an option changes. If a price changed or an item sold out while it was in the cart, say before payment which product changed and how.
- **Coupons and points:** if there are coupons the user can use, let them choose right there; folding the field for typing a code behind a button such as "Enter a code" (「코드 입력」) is recommended. Once applied, show separately in the total how much was taken off, and let the user remove it.
- **Check right before payment:** on the screen with the pay button, the user can see and edit what is being bought, the quantity, the delivery address, the total and its breakdown, and the payment method. Leave out items this purchase does not have, such as the delivery address when nothing is delivered. Items chosen on an express payment screen are edited on that screen. This screen also serves as the check before submitting in `form.md` "Multiple steps," so do not open another confirmation dialog showing the same content. Not adding a separate checkbox for agreeing that the purchase details were checked is recommended. Ask the owner to confirm whether one is needed, under "What to have confirmed" below.
- Judge hidden costs, preselected add-ons, and untrue deadlines or stock notices by `anti-slop.md` "Deceptive pattern review," and how amounts are written by `skills/ux-copy/references/copy.md` "Quantities, numbers, and currency."
- Fine: in a shop that charges shipping once for items bought together, the list shows "Shipping 3,000 won extra" (「배송비 3,000원 별도」) next to the price, and the total on the order form equals the products plus shipping. Counterexamples: a fee never seen before is added on the last screen. Only the "maximum discount price" (「최대 할인가」) is shown large, and the user learns the conditions when paying.
- Observe: go from the list to right before payment, writing down the amount on each screen, and compare them. Change the quantity, and apply and remove a coupon.

## Payment methods and the pay button

- **Guests:** whether to accept guest purchases is a product decision. If accepted, show it side by side with buying as a member, and suggest signing up after the purchase is finished. If not accepted, bring the user back after sign-in to the items in the cart and the order in progress.
- **Order and selection:** show the most used methods first. If you do not know which are used most, do not make it up; ask the product. If the method used for an earlier payment is known, selecting it in advance is recommended; for someone paying for the first time, leaving nothing selected and letting them choose is recommended. Show a method selected in advance before payment too, and let the user change it.
- **Provider guidelines:** for the size, shape, and wording of express payment buttons, the provider's guidelines come first. For Apple Pay and Google Pay, use the buttons they provide as they are and do not make them smaller than other payment buttons. Do not put the amount on those buttons; show the total near them. For a provider not listed here, check its guidelines, and if you could not check them, list it as open.
- **Card details:** look at this only when the product's own screen takes the card number. Take the number in one field; for whether to accept spaces, follow `states.md` "Accepted input formats." Do not ask for the card type. For the security code, do not use only an abbreviation; say where on the card it is and how many digits it has. If a billing address is taken and there is a delivery address too, preselect "same as delivery address" and open the fields only when it differs.
- **Pay button:** on a button the product makes itself that starts payment when pressed (including one that opens an external payment window), writing the amount and the action together, as in "Pay 12,000 won" (「12,000원 결제하기」), is recommended. On a button that does not start payment, write what happens next, as in "Go to order form" (「주문서로 가기」).
- Fine: the card used last time is selected and can be changed right beside it. Counterexamples: the user presses "Next" and the payment goes through. The user learns that signing up is required to pay only after filling in the whole order form.
- Observe: go up to right before payment as a first-time visitor, as a guest, and as someone who has paid before.

## Payment result

- **Processing:** while the payment is being processed, or the result is being looked up after returning from an external payment window, show that the payment is being checked. For duplicate submissions, follow "Submitting" in `form.md` "Input and validation."
- **When the result is unknown:** if there is no response, or the app was closed and reopened, and the result is not known, do not state it as failed or complete (`states.md` "Processing and feedback"). Say that the payment result has not been confirmed yet, and give a way to check it in the order history and a way to get help. Do not write "Checking" (「확인하고 있어요」) when nothing is being looked up. Unless the product contract guarantees that duplicate payment is prevented, do not offer a button to pay for the same order again before confirming that no payment was made. If the product has not decided how to find out the result, return it as a product decision.
- **Declined and cancelled:** tell apart a declined payment and a user who stopped on their own. Do not take a closed payment window alone to mean that the user stopped. If it is confirmed that the user stopped and no payment was made, do not report an error and return to the order form; if it could not be confirmed, follow "When the result is unknown" above. If it was declined, say first that no payment was made, then turn the reason the payment provider gave into what the user can do (correct the card details, use another method, contact the card company). In both cases the order details and delivery address remain (`states.md` "Preserving input").
- **Waiting for deposit:** for a method where the money is sent later, such as a virtual account, do not say the payment is complete. Along with "Waiting for your deposit" (「입금을 기다리고 있어요」), show the order number, amount, account, account holder, deposit deadline, and what happens after the deadline, and let the user copy the account number. Make this information available again in the order history.
- **Completion screen:** show that the order was placed, the order number, the amount paid and the method, what happens next and when (expected delivery date, start of use), a way to the order history, and a way to get help. Refreshing or going back does not pay again (`flow-ia.md` "Task burden and return"). Make the receipt or order record available later in the order history.
- **Order history for guests:** if guest purchases are accepted, provide a way to look up an order, such as by order number, and point to it when the result is unknown, while waiting for a deposit, and on the completion screen. For an unknown result, check that the order can be looked up even if the user never received an order number; if there is no such way, return it as a product decision.
- Fine: after the payment window is closed, the product confirms that no payment was made and returns to the order form with the coupon still applied. Counterexamples: a slow response shows "Payment failed, try again," and the user pays twice. "Payment complete" appears as soon as the virtual account is issued.
- Observe: in the payment provider's test environment or with a mock, cause success, decline, cancellation by the user, closing the window after approval, no response, and waiting for deposit one by one, and try refresh and back on the completion screen.

## When app store billing is used

For screens that use in-app billing of the App Store or Google Play, this section comes before the other sections.

- **What the store handles:** do not build choosing and changing the payment method, approving the payment, or cancelling separately in the app; lead to the screens the store provides.
- **Restoring purchases:** put a way to restore purchases on screens that sell a subscription or a one-time product the user keeps. People who reinstalled the app or changed devices see these screens even if they already bought it.
- **After the purchase:** show what was bought and whether it can be used now. Leave out items the store does not give the app. Do not show a purchase waiting for approval or payment as complete.
- **When a renewal payment fails:** when access ends follows the subscription status and expiry date the store reports.
- **Refunds:** for a refund the store reviews, do not state whether it will be granted, how much, or when; lead to the store's refund request screen. If the product refunds directly, follow "Before confirming" in "Cancellation and refund."

## Subscription

- **Screen that sells the subscription:** show the amount actually charged and the billing period most prominently. Keep a yearly price divided by month, or a discount rate, smaller than that. Near the subscribe button, state whether it renews automatically; if it does, also state the next billing date and how to cancel, and if it does not, until when it can be used and how to keep using it.
- **Free trial and introductory discount:** give the date it ends and the amount charged after that. To people who cannot get it, show the amount they will actually pay instead of this notice. Telling the user before it ends is recommended.
- **Existing subscribers:** mark the current plan, and before a change, show from when and how much will be charged.
- **Renewal payment failed:** say until when the service can still be used, together with a way to fix the payment method. When access ends is a product decision.
- **Cancelling:** for a subscription that renews automatically, make it findable in settings or subscription management, and let users cancel in the same place they subscribed. Before cancelling, say until when the service can be used and whether there is a refund; when done, say that it is cancelled. Let the user skip any survey asking for a reason.
- Judge layouts that obstruct cancelling or hold the user back repeatedly, and unannounced conversion to paid, by `anti-slop.md` "Deceptive pattern review," and retention wording by `skills/ux-copy/references/copy.md` "Defensive wording."
- Fine: "Free until January 7, then 9,900 won every month" is right above the subscribe button. Counterexamples: "4,900 won a month" is written large, but 58,800 won is charged at once. Users subscribe in the app but can cancel only by phone.
- Observe: in the payment provider's or store's test environment or with a mock, go through subscribing, the end of the trial, a failed renewal, and cancelling.

## Cancellation and refund

- **Where it starts:** start from that order in the order history. Show whether it can be cancelled now; if not, give the reason and another way (return, contact).
- **Before confirming:** show the amount to be refunded and how it is worked out (return shipping, what happens to used coupons and points), where the refund goes, and how long it takes. If partial cancellation is possible, let the user choose by product. If the order has not been paid by deposit yet, say that no money was taken instead of showing a refund; if it was paid through a virtual account, ask for the account to refund to.
- **Afterwards:** in the order history, tell apart a cancellation request received and a refund completed. If the day the money actually arrives differs by card company, say so.
- **Non-refundable products:** if cancellation is limited, as with digital content or made-to-order items, say so before payment, not after.
- Fine: when cancelling one of two products breaks the free shipping condition, the user knows before confirming that shipping will be deducted from the refund. Counterexample: it says "Cancelled," but there is no telling when the money will arrive.
- Observe: in a test environment or with a mock, make a full and a partial cancellation, and see whether the status in the order history changes.

## What to have confirmed

Ask the owner to confirm only what applies to the screen.

- **When selling digital products in an app:** whether the billing of the store it ships to must be used, whether users may be directed to external payment, and what the subscription screen must include.
- **When selling in Korea:** the total amount to show on the screen where a price first appears and which costs may be left out, what must be stated and confirmed right before payment and how, separate consent before a conversion to paid or a price increase and its timing, how to cancel, the withdrawal period and the notice and consent for products where withdrawal is limited, the refund deadline, and providing seller information and transaction records.
