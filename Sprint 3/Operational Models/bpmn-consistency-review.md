BPMN Consistency

This reviews the consistency between the strategic, operational and Camunda implementations.

Strategic to operational

'Validate and publish product listings’ maps to Operational Model 1 (F1 – add new product).
'Manage inventory and availability’ maps to Operational Model 2 (F2 – amend stock and seasonal availability).
Participants for external pools in the strategic BPMN (Producer, Customer and Certification Verification Service) are covered by the operational models.
F2 includes a customer pool and message flow that corresponds to the customer pool in the strategic model, relating to availability information.
F1 also makes use of the Certification Verification Service for the organic verification, which is as in the strategic model.

As a team
The Sprint 3 strategic model contains two versions of each functional area; for example ‘Manage inventory and availability’ and ‘Manage Stock and Seasonal Availability’, and ‘Validate and publish product listings’ and ‘Manage Product Listings’. Only one should be included for each area.
It continues to include ‘Producers Operational BPMN Draft’ and ‘Customers Operational BPMN Draft’ pools. These appear to have been copied from draft models.

i models to operational

SR ‘Submit Product Details’ (Registered Producer) maps to the product information task in F1.
SR ‘Update Stock and Seasons’ (Registered Producer) maps to F2’s Select product and amend stock/season and Amend stock details.
SR ‘Validate Data’ (Marketplace System) maps to the validation section in F1 and to F2’s Validate stock and season details.
SR ‘Verify Organic Certificate’ (Marketplace System) maps to F1’s organic verification.
SR ‘Update Display’ (Marketplace System) maps to F1’s publish product and to F2’s Set availability (available, not available or hidden) and publish availability.
SR ‘Correct invalid or missing product details’ maps to the amend sections in F1 and F2.
SR Customer dependents ‘Product and Availability information’ and ‘Accurate Availability information’ map to the publishing function in F1 and the availability publishing in F2.

Operational Model 1 and 2
Consistency

Both models are based on Camunda 8.10 and utilise Camunda 8 Run, Desktop Modeler and a Python worker using the camunda-orchestration-sdk.
Camunda user tasks with associated forms are used in both.
They follow the same format – validation, returning to an amend task if data is invalid, decision gateways and exception handling.
Capitalised BPMN exception codes are also used in both – VERIFICATION_SERVICE_UNAVAILABLE (F1), and SAVE_FAILED (F2).
In addition, both processes have a test timer function to enable rapid testing. These are retryDelay (F1) and seasonWaitTest (F2).
The same validation variable, hasInvalidInfo, is included in each.
Alongside this, there is consistency in the README format.

Changes made in this review (for F2)
Job type

Previously, both F1 and F2 had notify_producer as their job type. This enabled a single worker to process jobs from both processes. However, F2 now uses notify_producer_failure and notify_producer_status.
Validation variable
Previously, F2 had validInfo. This has now been altered to hasInvalidInfo to be consistent with F1.
Form keys
Previously, the two stock forms had form keys of authorisedUserID and authorisedUserId. Both have now been standardised to authorisedUserId.
Season start and end dates have also been made mandatory on the stock forms so that they are consistent with the validation.
File naming
Spaces have been removed from F2 file names.
Variations

Whilst F1 employs hyphens (e.g. publish-product, verify-organic-certificate) and a combination of hyphens and underscores (notify_producer, service_check) in job types, F2 only includes underscores. It would appear that F1 should also adopt an all-underscore format for its job types, perhaps in Task 2.
Process ID
F1 has the default process ID of Process_1z6p3kp. F2 has stock-availability-update. A more meaningful ID, such as product-listing, would be suitable for F1.
Sign in
Whilst F1 has its own demonstration sign in form, F2 references the common producer-sign-in process via a call activity. Within the live system, producers sign in in the same way. Therefore, F1 should also reference the common call activity in Task 2.
Although these variations do not affect the functioning of the processes, internal consistency is maintained. They have not been amended to prevent disrupting a previously successfully implemented process prior to its submission.

## Repository

Historical versions of F2’s BPMN can still be found in bpmn/ and operational-bpmn2-implementation-bandara/. The latest version is located in Sprint 3/Operational Models/Operational Model 2.
Previous versions of F1 can also be found in bpmn/ and in Sprint 2 Submission/. The most recent version is contained in Sprint 3/Operational Models/Operational Model 1.