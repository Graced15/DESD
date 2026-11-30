# How to Run My BPMN

## Requirements
- Camunda 8 Run (8.10.9)
- Camunda Desktop Modeler
- Python 3 (tested with 3.14.2)

## 1. Start Camunda

Download Camunda 8 Run and put the `c8run-8.10.9` folder in Downloads.

Open Terminal and run:

```bash
cd ~/Downloads/c8run-8.10.9
./start.sh
```

Wait for Camunda to start.

## 2. Deploy Files

In Camunda Desktop Modeler, open and deploy these files from the `camunda` folder:

1. `sign_in_demo.form`
2. `product_details.form`
3. `operational-bpmn1-implementation-patryk.bpmn`

## 3. Start Python Workers

Open another Terminal in the project's `python` folder and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export CAMUNDA_REST_ADDRESS="http://localhost:8080/v2"
export CAMUNDA_AUTH_STRATEGY=NONE
python main.py
```

Wait for the workers to start. Leave both Terminals open.

## 4. Test the BPMN

Open http://localhost:8080/tasklist to complete user tasks.

Check the results at http://localhost:8080/operate.

Login: `demo` / `demo`

### Normal Product

Start a new instance with:

```json
{"accountExists": true}
```

Complete the sign-in and product details tasks. Leave Organic unchecked.

The product should be published.

### Organic Product

Use the same starting variables but select Organic in the product details form.

- `ORG-001` is a valid certificate.
- Any other certificate number is invalid.

If the certificate is invalid, the producer is notified and asked to edit their product details.

### Temporary Service Outage

Start a new instance with:

```json
{
    "accountExists": true,
    "serviceAvailable": false,
    "serviceWillRecover": true,
    "retryCount": 0,
    "retryDelay": "PT5S"
}
```

Complete the sign-in and product details tasks using `ORG-001` as the organic certificate number.

The service should recover after the first check and the product should be published.

### Persistent Service Outage

Start a new instance with:

```json
{
    "accountExists": true,
    "serviceAvailable": false,
    "serviceWillRecover": false,
    "retryCount": 0,
    "retryDelay": "PT5S"
}
```

Complete the sign-in and product details tasks using `ORG-001` as the organic certificate number.

After two unsuccessful checks, the process should end with manual review required.

The default retry delay is four hours. `PT5S` reduces this to five seconds for testing.

### No Account

Start a new instance with:

```json
{"accountExists": false}
```

Complete the registration redirect task.

### Other Tests

- Leave successful sign-in unchecked to test the sign-in retry.
- Enter invalid product details to test validation.
- Enter an availability end date before the start date to test the correction loop.
- Enter a best-before date before the harvest date to test date validation.

## 5. Python Workers

The four workers handle:

- Product publishing
- Organic certificate verification
- Invalid certificate notifications
- Service availability and retry counting

Sign-in, certificate verification, notifications and product publishing are simulated.
