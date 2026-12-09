# F2 Test Plan - Updating Stock Levels and Seasonal Availability

Tested on 09/12/2026 on Camunda 8 Run 8.10.9 with the Python worker running. Each test starts an instance, completes the sign-in and stock forms with the values below, then the path and variables are checked in Operate and the worker log checked in the terminal.

Values used unless the test needed otherwise:
Product ID: P001
Product name: Apples, 
Current stock = 5
Reason = Test(num)
 Authorised user ID = U001
 Submission date 09/12/2026

## Test 1 - Invalid info

.What is checked: invalid data is sent back to the producer to fix
. Whats done: New stock 10, leave the season end date out (or end before start)
.What Should happen: hasInvalidInfo = true => Edit stock details. After fixing it, hasInvalidInfo = false and continues.
.What actually happened: End date was before the start date so validation set hasInvalidInfo to true and it went to Edit stock details. After fixing the end date it validated, saved and then finished as available 
. Pass/Fail: Pass

## Test 2 - Out of stock

What I check: stock 0, makes product unavailable, also in season
What I shall do: New stock 0, season 1/11/2026 to 31/12/2026
Is stock 0? Should occur yes -> Mark product as out of stock -> Publish -> Notify -> Inventory update complete, productStatus = out of stock
What happened: Stock was 0 so it went straight to Mark product unavailable without checking the season then published and notified the producer. productStatus availability unavailable.
Pass / Fail: Pass

## Test 3 - Restocked in season

What I check: stock > 0 and in season and the product is available
Here’s what I’m going to do. New stock 10, season 01/11/2026 - 31/12/2026 
Should be: Mark product available -> Publish -> Notify -> Stock update finished, productStatus = available
What actually happened: Valid, stock >0 and today is within season dates so it went to Mark product available, published and notified producer. productStatus instock.
Pass/Fail: Pass 

## Test 4 - Restocked out of season

What I'm checking: stock above 0 but out of season hides product
What I'm going to do: New stock 10, season not yet started e.g. 01/01/2027 - 31/03/2027
Season over? Should happen? product -> Keep product hidden until season starts, nostatus = hidden, instance waits at season start timer
The season hasn't started yet so it went Has the season ended? What really happened: no -> Keep product hidden until the season starts and the instance waited at the Season start date timer. productStatus hidden. Checked and the instance was cancelled so I didn't wait till January.
Pass/Fail: Pass 


## Test 5 - Save fails then retry

What I verify: Failed save is caught and producer can retry
Here’s what I’ll do: {"simulateSaveFailure": true} New stock 10 Season 01/11/2026 - 31/12/2026 Then, complete Edit stock details again
Should occur: SAVE_FAILED -> Save failed boundary -> Notify producer of failure -> Edit stock details -> retry saves -> available -> Stock update completed 
What actually happened The save threw SAVE_FAILED, it was caught by the Save failed boundary, the producer was notified and it returned to Edit stock details. Retry was saved and completed as available.
Pass/Fail: Pass

## Test 6 - Sign in

What I'm checking: the sign-in call activity runs the reusable sign-in process and returns to F2
What I'll do: Complete the Sign in task
Should happen: producer-sign-in instance completes, F2 carries on to Select product and update stock/season
What actually happened: The producer-sign-in process ran and completed, then F2 carried on to the stock form and finished. The sign-in details (username, password) stayed in the sign-in process and weren't passed back to F2.
Pass/Fail: Pass

## Test 7 - Season starts

What I'm checking: a hidden product becomes available when its season starts
What I'll do: Start with {"seasonWaitTest": "PT10S"}, New stock 10, season starting in the future
Should happen: hidden -> timer fires after 10 seconds -> Mark product available -> Publish -> Notify -> Stock update completed, productStatus = available
What actually happened: Product was hidden, the timer fired after 10 seconds, then it went to Mark product available, published and notified the producer. productStatus available.
Pass/Fail: Pass

## Test 8 - Season already ended

What I'm checking: a product whose season is over doesn't go down the same route as one whose season hasn't started
What I'll do: New stock 10, season that has already ended, e.g. 01/03/2026 - 30/06/2026
Should happen: Is product in season? no -> Has season ended? yes -> Mark product out of season -> Publish -> Notify -> Stock update completed, productStatus = out of season, no timer
What actually happened: Season had already ended so it went Has season ended? yes -> Mark product out of season instead of the timer route, then published and notified the producer. productStatus out of season.
Pass/Fail: Pass

---

## Summary

All 8 tests passed.
