BPMN Consistency

This reviews the consistency between the strategic, operational and Camunda implementations.

Strategic to operational

'Validate and publish product listings’ maps to Operational Model 1 (F1 – add new product).
'Manage inventory and availability’ maps to Operational Model 2 (F2 – amend stock and seasonal availability).
The roles of the Producer, Customer and Certification Verification Service in the strategic BPMN are also reflected in the operational models.
F2 includes a customer pool and message flow that corresponds to the customer pool in the strategic model, relating to availability information.
F1 uses a simulated Certification Verification Service for organic certificate verification, as represented in the strategic model.

As a team
Different versions of the strategic BPMN were developed and compared throughout Task 1. The final version was selected based on its consistency with our two operational models and how well it represents the overall system. The earlier versions have been retained as evidence of our development.

I* models to operational

SR ‘Submit Product Details’ (Registered Producer) maps to the product information task in F1.
SR ‘Update Stock and Seasons’ (Registered Producer) maps to F2’s Select product and amend stock/season and Amend stock details.
SR ‘Validate Data’ (Marketplace System) maps to the validation section in F1 and to F2’s Validate stock and season details.
SR ‘Verify Organic Certificate’ (Marketplace System) maps to F1’s organic verification.
SR ‘Update Display’ (Marketplace System) maps to F1’s publish product and to F2’s Set availability (available, unavailable, hidden or out of season) and publish availability.
SR ‘Correct invalid or missing product details’ maps to the amend sections in F1 and F2.
SR Customer dependencies ‘Product and Availability information’ and ‘Accurate Availability information’ map to the publishing function in F1 and the availability publishing in F2.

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

Previously, both F1 and F2 had notify_producer as their job type. This could cause the wrong worker to pick up jobs when both implementations were running. However, F2 now uses notify_producer_failure and notify_producer_status.
Validation variable
Previously, F2's validation gateway checked validInfo instead of hasInvalidInfo. This has now been corrected to match the variable returned by the worker and maintain consistency with F1.
Form keys
Previously, the two stock forms had form keys of authorisedUserID and authorisedUserId. Both have now been standardised to authorisedUserId.
Season start and end dates have also been made mandatory on the stock forms so that they are consistent with the validation.
File naming
Spaces have been removed from F2 file names.
Variations

F1 uses both hyphens and underscores in its job type names, while F2 only uses underscores. Job type naming could be standardised across both models in Task 2.
Process ID
F1 has the default process ID of Process_1z6p3kp. F2 has stock-availability-update. A more meaningful ID, such as product-listing, would be suitable for F1.
Sign in
Whilst F1 has its own demonstration sign in form, F2 references the common producer-sign-in process via a call activity. Within the live system, producers sign in in the same way. Therefore, F1 should also reference the common call activity in Task 2.
These variations do not prevent the processes from working correctly. They have been left unchanged to avoid disrupting the tested implementations before submission and can be addressed during Task 2.

## Repository

Historical versions of F2’s BPMN can still be found in bpmn/ and operational-bpmn2-implementation-bandara/. The latest version is located in Sprint 3/Operational Models/Operational Model 2.
Previous versions of F1 can also be found in bpmn/ and in Sprint 2 Submission/. The most recent version is contained in Sprint 3/Operational Models/Operational Model 1.
