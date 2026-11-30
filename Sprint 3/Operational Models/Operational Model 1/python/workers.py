
from camunda_orchestration_sdk import (
    CamundaAsyncClient,
    ConnectedJobContext,
    WorkerConfig,
    JobError,
)


async def publish_product(job: ConnectedJobContext) -> dict[str, object]:
    # Read the product details submitted through the Camunda Form.
    variables = job.variables.to_dict()
    product_name = variables.get("productName")

    if not isinstance(product_name, str) or not product_name.strip():
        raise ValueError("Product name is missing")

    # Simulate publishing the product.
    job.log.info(f"Publishing product: {product_name}")

    # Return the publication result to the Camunda process.
    return {
        "publicationStatus": "published",
        "publishedProductName": product_name,
    }


async def verify_organic_certificate(job: ConnectedJobContext) -> dict[str, object]:
    # Get process variables
    variables = job.variables.to_dict()
    certificate_number = variables.get("certificateNumber")
    service_available = variables.get("serviceAvailable", True)

    # Check service availability
    if not service_available:
        raise JobError(
            error_code="VERIFICATION_SERVICE_UNAVAILABLE",
            message="Verification service is unavailable",
        )

    # Simulate verification
    valid_certificates = ["ORG-001"]
    certificate_valid = certificate_number in valid_certificates

    job.log.info(f"Certificate valid: {certificate_valid}")

    return {
        "certificateValid": certificate_valid,
    }

async def notify_producer(job: ConnectedJobContext) -> dict[str, object]:
    # Get product name
    variables = job.variables.to_dict()
    product_name = variables.get("productName")

    # Simulate notification
    message = f"Invalid organic certificate for {product_name}"
    job.log.info(message)

    return {
        "notificationSent": True,
        "notificationMessage": message,
    }

async def check_service(job: ConnectedJobContext) -> dict[str, object]:
    # Get retry count
    variables = job.variables.to_dict()
    retry_count = variables.get("retryCount", 0) + 1

    # Simulate service recovery
    service_available = variables.get("serviceWillRecover", True)

    job.log.info(f"Service available: {service_available}")
    job.log.info(f"Retry count: {retry_count}")

    return {
        "serviceAvailable": service_available,
        "retryCount": retry_count,
    }

def register_workers(client: CamundaAsyncClient) -> None:
    client.create_job_worker(
        config=WorkerConfig(
            job_type="publish-product",
            job_timeout_milliseconds=30_000,
            max_concurrent_jobs=5,
            worker_name="product-publisher",
        ),
        callback=publish_product,
        execution_strategy="async",
    )

    client.create_job_worker(
        config=WorkerConfig(
            job_type="verify-organic-certificate",
            job_timeout_milliseconds=30_000,
            max_concurrent_jobs=5,
            worker_name="certificate-verifier",
        ),
        callback=verify_organic_certificate,
        execution_strategy="async",
    )

    client.create_job_worker(
        config=WorkerConfig(
            job_type="notify_producer",
            job_timeout_milliseconds=30_000,
            max_concurrent_jobs=5,
            worker_name="producer-notifier",
        ),
        callback=notify_producer,
        execution_strategy="async",
    )

    client.create_job_worker(
        config=WorkerConfig(
            job_type="service_check",
            job_timeout_milliseconds=30_000,
            max_concurrent_jobs=5,
            worker_name="service-checker",
        ),
        callback=check_service,
        execution_strategy="async",
    )