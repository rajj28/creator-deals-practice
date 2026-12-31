# Tickets

Do one at a time. For each one:

1. Make the bug happen, in the browser at `/docs` or with its test.
2. Find the cause before you change anything.
3. Make the smallest fix you can.
4. Run all the tests again.
5. Explain the bug and the fix out loud, as if to a teammate.

## Ticket 1: Importing a deal crashes

Some brands leave out `notes` when they send us a deal, and the import fails with a 500 error. A missing note should be saved as empty text.

One brand also sent a deal with no `budget`, and that crashed too. A deal without a budget should be turned down with a 422 error, not saved.

To see it, send this to `POST /deals/import`:

```json
{
  "creator_id": 1,
  "brand": {"name": "Glow Labs"},
  "budget": {"amount": 12000, "currency": "INR"}
}
```

Test: `python -m pytest tests/test_1_import.py`

## Ticket 2: The earnings report lists people twice

Finance says Meera and Sana each show up twice in `GET /reports/earnings`, with part of their money on each line. Each creator should appear once, with everything they've been paid.

Test: `python -m pytest tests/test_2_report.py`

## Ticket 3: The creators page keeps getting slower

`GET /creators` was fast at launch. It gets slower as we add creators, even though it shows the same few details for each one. It should run the same number of database queries however many creators there are.

Test: `python -m pytest tests/test_3_creators.py`

## Ticket 4: A creator was paid twice

The payment company took too long to answer, our code tried again, and Meera was paid twice for one deal. Each deal must be paid once, even if the payment company times out or the whole job runs again.

To see it, start the app with fresh data, send `POST /deals/3/payout`, then open `GET /provider/payments`. One deal shows two payments.

Test: `python -m pytest tests/test_4_payouts.py`

## Ticket 5: Reading a brief sometimes crashes

`POST /briefs/extract` works most of the time. Now and then the AI model's reply is cut off or has the wrong kind of data in it, and the request fails with a 500 error.

If a reply can't be used, ask the model once more. If the second reply can't be used either, return a 502 error that says `Could not read the brief`.

To see it, send the same brief twice in a row.

Test: `python -m pytest tests/test_5_briefs.py`

## Harder tickets

These have no tests. Write a failing test first, then make it pass.

### Ticket 6: Show everyone in the earnings report

Dev has no paid deals, so he's missing from `GET /reports/earnings`. Finance wants every creator listed, with 0 for anyone who hasn't been paid. Two of the current tests will need to change too.

### Ticket 7: The same deal is saved twice

When our server is slow, some brands send the same deal again and we save it twice. Brands can now send a `reference` with each deal, such as `"GLOW-118"`. The same brand and reference should only ever be saved once, even if two copies arrive at the same moment.
