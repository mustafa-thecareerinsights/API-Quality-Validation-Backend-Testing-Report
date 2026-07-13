# Defect Observation Report

**Prepared by:** Ruknuddin Asrari  
**Role:** Software Quality Engineer  
**Organization:** The Career Insights  
**Date:** 07 Jul 2026  

## Purpose

This document lists API quality issues identified during backend validation.

## Defects / Observations

|Defect ID|Title|Endpoint|Severity|Priority|Status|Observation|Recommended Fix|
|---|---|---|---|---|---|---|---|
|OBS-001|Missing required product name returns 500 instead of 400|POST /api/products|High|High|Open|Expected 400 validation response; actual 500 Internal Server Error|Add backend required-field validation and exception mapping for missing name field.|
|OBS-002|Duplicate SKU accepted during product creation|POST /api/products|Medium|High|Open|Expected 409 duplicate conflict; actual product created successfully|Add unique SKU validation before database insert and return 409 Conflict.|
|OBS-003|Error response structure is inconsistent for security/special-character input|POST /api/products|Medium|Medium|Open|Some error responses lack standard error_code and details fields|Standardize error response schema across API.|

---
Prepared by Ruknuddin Asrari - Software Quality Engineer - The Career Insights
