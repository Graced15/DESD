# Operational Model 2 - Updating Stock Levels and Seasonal Availability

Author: Campbell Clark

## Requirements
- Camunda 8 Run (8.10.9)
- Camunda Desktop Modeler
- Python 3.12

## 1. Start Camunda

```bash
cd ~/Downloads/c8run-8.10.9
./start.sh
```

Wait for "All processes are running and healthy".

## 2. Deploy files

In Desktop Modeler, deploy these from the `camunda` folder in this order:

1. `form-update-stock.form`
2. `form-edit-stock.form`
3. `producer-sign-in.form`
4. `producer-sign-in.bpmn`
5. `stock-availability-update.bpmn`

## 3. Start the Python worker

Open another terminal in the `python` folder:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export CAMUNDA_REST_ADDRESS="http://localhost:8080/v2"
export CAMUNDA_AUTH_STRATEGY=NONE
python main.py
```

Leave both terminals open.

## 4. Test the process

- Start an instance from Desktop Modeler
- Complete the tasks at http://localhost:8080/tasklist
- Check the path and variables at http://localhost:8080/operate
- Login: demo / demo
- Pick dates from the calendar in the forms

Test values and results are in `Sprint 3/Testing Evidence/Operational Model 2`.

Test switches (start the instance with these variables):
- `{"simulateSaveFailure": true}` - the first save fails to test the error path, the retry then succeeds
- `{"seasonWaitTest": "PT10S"}` - the season start timer waits 10 seconds instead of until the real season start date

## 5. How it works

- Sign in producer - call activity to the reusable `producer-sign-in` process. Only the result comes back, the sign-in variables stay in the sign-in process
- Select product and update stock/season - user task with the Update Stock form
- Validate stock details - sets hasInvalidInfo, checks product ID and name, stock is 0 or more, both season dates present, end date not before start date
- Is any info invalid? -> yes: Edit stock details and validate again
- Save stock details - saves to `stock_store.json` (stands in for the inventory database). Error boundary catches SAVE_FAILED
- Is stock zero? -> yes: Mark product unavailable
- Is product in season? -> yes: Mark product available
- No -> Has season ended? -> yes: Mark product out of season / no: Keep product hidden until season starts, then a timer waits for the season start date and marks it available
- Publish availability -> Notify producer -> Stock update completed

## 6. Python worker job types

| Job type | What it does |
|---|---|
| validate_stock | Validates the form data, returns hasInvalidInfo |
| save_stock_details | Saves the update or throws SAVE_FAILED |
| product_unavailable | productStatus = unavailable |
| product_available | productStatus = available |
| hide_product | productStatus = hidden |
| season_ended | productStatus = out of season |
| availability_published | Simulates updating the marketplace |
| notify_producer_status | Simulates telling the producer the result |
| notify_producer_failure | Simulates telling the producer the save failed |

Saving, publishing and notifications are simulated.

## 7. Traceability

- i* SR model - "Update Stock and Seasons" (Registered Producer) -> the producer form tasks
- i* SR model - "Validate Data" (Marketplace System) -> Validate stock details
- i* SR model - "Update Display" (Marketplace System) -> Mark available / unavailable / hidden + Publish availability
- i* SR model - Customer "Accurate Availability information" -> Publish availability + message flow to the Customer pool
- Strategic BPMN - "Manage inventory and availability" -> this whole process

## 8. Task 2

- The worker functions are the business logic for stock management and can be reused as the back end services in Task 2
- Process variables (productId, newStockQuantity, seasonStartDate, seasonEndDate, productStatus) define the data the Task 2 application needs to send and receive
- The JSON store would be replaced by the Task 2 database

## AI use

AI assistance (Claude) was used to help write and debug the Python worker, help run the tests, fix form configuration and organise the repository. The BPMN models were designed by me.
