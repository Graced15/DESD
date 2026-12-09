# F2 Test Plan - Updating Stock Levels and Seasonal Availability

Tested on Camunda 8 Run 8.10.9 with the Python worker running. Each test was started from Desktop Modeler, user tasks completed in Tasklist, then the path and variables checked in Operate and the worker log checked in the terminal.

Values used unless the test says otherwise:
- Product ID P001, Product name Apples, Current stock 5
- Reason Weekly stock check, Authorised user ID U001, Submission date today

Screenshots for each test are in `Screenshots`, named Test ## - name path / variables / worker.

---

## Test 1 - Invalid info

- What I'm checking: invalid data is sent back to the producer to fix
- What I'll do: New stock 10, leave the season end date out (or end before start)
- Should happen: hasInvalidInfo = true -> Edit stock details. After fixing it, hasInvalidInfo = false and it carries on
- What actually happened:
- Pass/Fail:

## Test 2 - Out of stock

- What I'm checking: stock 0 makes the product unavailable, even when in season
- What I'll do: New stock 0, season 01/11/2026 - 31/12/2026
- Should happen: Is stock zero? yes -> Mark product unavailable -> Publish -> Notify -> Stock update completed, productStatus = unavailable
- What actually happened:
- Pass/Fail:

## Test 3 - Restocked in season

- What I'm checking: stock above 0 and in season makes the product available
- What I'll do: New stock 10, season 01/11/2026 - 31/12/2026
- Should happen: Mark product available -> Publish -> Notify -> Stock update completed, productStatus = available
- What actually happened:
- Pass/Fail:

## Test 4 - Restocked out of season

- What I'm checking: stock above 0 but out of season keeps the product hidden
- What I'll do: New stock 10, season that hasn't started yet, e.g. 01/01/2027 - 31/03/2027
- Should happen: Has season ended? no -> Keep product hidden until season starts, productStatus = hidden, instance waits at the season start timer
- What actually happened:
- Pass/Fail:

## Test 5 - Save fails then retry

- What I'm checking: a failed save is caught and the producer can retry
- What I'll do: Start with {"simulateSaveFailure": true}, New stock 10, season 01/11/2026 - 31/12/2026, then complete Edit stock details again
- Should happen: SAVE_FAILED -> Save failed boundary -> Notify producer of failure -> Edit stock details -> retry saves -> available -> Stock update completed
- What actually happened:
- Pass/Fail:

## Test 6 - Sign in

- What I'm checking: the sign-in call activity runs the reusable sign-in process and returns to F2
- What I'll do: Complete the Sign in task
- Should happen: producer-sign-in instance completes, F2 carries on to Select product and update stock/season
- What actually happened:
- Pass/Fail:

## Test 7 - Season starts

- What I'm checking: a hidden product becomes available when its season starts
- What I'll do: Start with {"seasonWaitTest": "PT10S"}, New stock 10, season starting in the future
- Should happen: hidden -> timer fires after 10 seconds -> Mark product available -> Publish -> Notify -> Stock update completed, productStatus = available
- What actually happened:
- Pass/Fail:

## Test 8 - Season already ended

- What I'm checking: a product whose season is over doesn't go down the same route as one whose season hasn't started
- What I'll do: New stock 10, season that has already ended, e.g. 01/03/2026 - 30/06/2026
- Should happen: Is product in season? no -> Has season ended? yes -> Mark product out of season -> Publish -> Notify -> Stock update completed, productStatus = out of season, no timer
- What actually happened:
- Pass/Fail:

---

## Summary

| Test | Path | Result |
|---|---|---|
| 1 | Invalid -> Edit stock details | |
| 2 | Stock 0 -> unavailable | |
| 3 | In season -> available | |
| 4 | Out of season -> hidden | |
| 5 | Save fails -> retry | |
| 6 | Sign in call activity | |
| 7 | Season starts -> available | |
| 8 | Season ended -> out of season | |
