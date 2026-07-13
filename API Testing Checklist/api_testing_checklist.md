# API Testing Checklist

**Prepared by:** Ruknuddin Asrari  
**Role:** Software Quality Engineer  
**Organization:** The Career Insights  
**Date:** 07 Jul 2026  

## Purpose

This checklist confirms whether backend/API functionality meets request validation, response accuracy, error handling, data consistency, security basics, and performance expectations.

## Checklist

|ID|Area|Check Point|Status|Severity|Priority|Evidence/Reference|
|---|---|---|---|---|---|---|
|CHK-001|Endpoint availability|GET /api/users returns 200 and valid response|Pass|Low|Medium|Verified|
|CHK-002|GET request validation|GET /api/products returns product list with expected schema|Pass|Low|Medium|Verified|
|CHK-003|POST request validation|POST /api/products creates a product with valid payload|Pass|Low|High|Verified|
|CHK-004|PUT request validation|PUT /api/products/{id} updates allowed product fields|Pass|Low|High|Verified|
|CHK-005|DELETE request validation|DELETE /api/products/{id} removes selected record|Pass|Low|High|Verified|
|CHK-006|Mandatory field validation|Missing product name should return 400 validation error|Fail|High|High|OBS-001|
|CHK-007|Duplicate data handling|Duplicate SKU should not create duplicate product|Fail|Medium|High|OBS-002|
|CHK-008|Invalid ID handling|Invalid resource ID should return 404 or proper validation message|Pass|Low|Medium|Verified|
|CHK-009|Invalid payload handling|Malformed JSON should return controlled 400 response|Pass|Medium|High|Verified|
|CHK-010|Response code accuracy|Success and failure cases use appropriate HTTP status codes|Partial Pass|High|High|OBS-001|
|CHK-011|Response body structure|Response contains status, message, and data/error object consistently|Partial Pass|Medium|Medium|OBS-003|
|CHK-012|Error message clarity|Validation errors are clear and user/developer friendly|Partial Pass|Medium|Medium|OBS-003|
|CHK-013|Basic security validation|Unauthorized request to protected route returns 401|Pass|Medium|High|Verified|
|CHK-014|Data consistency|Created and updated records persist correctly after retrieval|Pass|Low|High|Verified|
|CHK-015|Basic performance observation|API response time stays below 500 ms for normal requests|Pass|Low|Medium|Verified|

---
Prepared by Ruknuddin Asrari - Software Quality Engineer - The Career Insights
