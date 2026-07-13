# API Test Case Document

**Prepared by:** Ruknuddin Asrari  
**Role:** Software Quality Engineer  
**Organization:** The Career Insights  
**Date:** 07 Jul 2026  

## Testing Scope

GET, POST, PUT, and DELETE operations were validated using users, products, orders, and employee record endpoints. Positive and negative scenarios were included.

## Test Cases

|Test Case ID|Method|Endpoint|Scenario Type|Scenario|Input Data|Expected Status|Expected Result|Actual Status|Remarks|
|---|---|---|---|---|---|---|---|---|---|
|TC-001|GET|/api/users|Positive|Fetch all users|No payload|200|User list returned with id, name, email|Pass|Response structure valid|
|TC-002|GET|/api/users/1|Positive|Fetch user by valid ID|No payload|200|Single user details returned|Pass|Verified data object|
|TC-003|GET|/api/users/999|Negative|Fetch user by invalid ID|No payload|404|Controlled not found response|Pass|No server error|
|TC-004|POST|/api/users|Positive|Create user with valid fields|name,email,role|201|User created and id generated|Pass|Mandatory fields accepted|
|TC-005|POST|/api/users|Negative|Create user without email|name,role|400|Email required validation message|Pass|Validation handled|
|TC-006|POST|/api/users|Negative|Create user with invalid email format|invalid email|400|Invalid email message|Pass|Format validation working|
|TC-007|GET|/api/products|Positive|Fetch products list|No payload|200|Product list returned|Pass|Schema verified|
|TC-008|POST|/api/products|Positive|Create product with valid payload|name,sku,price,stock|201|Product created|Pass|Data persisted|
|TC-009|POST|/api/products|Negative|Create product missing name|sku,price,stock|400|Name required message|Fail|Actual 500 returned - OBS-001|
|TC-010|POST|/api/products|Negative|Create product with duplicate SKU|duplicate SKU|409|Duplicate SKU error|Fail|Duplicate accepted - OBS-002|
|TC-011|POST|/api/products|Negative|Create product with negative price|price:-20|400|Invalid price message|Pass|Boundary handled|
|TC-012|PUT|/api/products/1|Positive|Update product price|price:49.99|200|Updated product returned|Pass|Data saved|
|TC-013|PUT|/api/products/999|Negative|Update invalid product ID|valid payload|404|Not found response|Pass|Controlled error|
|TC-014|DELETE|/api/products/1|Positive|Delete existing product|No payload|200|Deleted message returned|Pass|Delete validated|
|TC-015|DELETE|/api/products/999|Negative|Delete invalid product ID|No payload|404|Not found response|Pass|Controlled error|
|TC-016|POST|/api/orders|Positive|Create order with valid product and quantity|productId,qty|201|Order created|Pass|Stock checked|
|TC-017|POST|/api/orders|Negative|Create order with missing productId|qty only|400|Product required error|Pass|Validation handled|
|TC-018|POST|/api/orders|Negative|Create order with quantity greater than stock|qty:999|400|Insufficient stock error|Pass|Business rule handled|
|TC-019|GET|/api/orders|Positive|Fetch order list|No payload|200|Order list returned|Pass|Response valid|
|TC-020|GET|/api/employee-records|Positive|Fetch employee records|No payload|200|Employee list returned|Pass|Response valid|
|TC-021|POST|/api/employee-records|Negative|Create employee without designation|missing designation|400|Designation required error|Pass|Required validation OK|
|TC-022|POST|/api/employee-records|Negative|Create employee with invalid phone|phone:123|400|Invalid phone error|Pass|Format validation OK|
|TC-023|GET|/api/products?limit=10|Positive|Validate query parameter pagination|limit=10|200|Max 10 records returned|Pass|Limit handled|
|TC-024|GET|/api/products?limit=abc|Negative|Validate invalid query parameter|limit=abc|400|Invalid limit message|Pass|Error handled|
|TC-025|POST|/api/products|Negative|Submit malformed JSON body|broken JSON|400|Malformed JSON response|Pass|No crash|
|TC-026|GET|/api/admin/reports|Negative|Access protected report without token|No token|401|Unauthorized message|Pass|Security basic OK|
|TC-027|GET|/api/products|Performance|Verify response time under normal load|No payload|200|Response under 500 ms|Pass|Avg 180 ms|
|TC-028|POST|/api/products|Security|Validate script input handling|<script>alert(1)</script>|400|Input rejected or sanitized|Partial Pass|Needs stronger message - OBS-003|

---
Prepared by Ruknuddin Asrari - Software Quality Engineer - The Career Insights
