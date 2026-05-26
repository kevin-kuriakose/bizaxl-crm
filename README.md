# BizAxl CRM

CRM & Lead management for BizAxl ERP.

## Requires
- bizaxl_erp

## DocTypes
- BA Lead (with customer conversion)
- BA Opportunity (with items & weighted amount)
- BA Campaign, BA Prospect, BA CRM Note

## Installation
```bash
bench get-app https://github.com/kevin-kuriakose/bizaxl-crm.git
bench --site yoursite install-app bizaxl_crm
bench --site yoursite migrate
```
