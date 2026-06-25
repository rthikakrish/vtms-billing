from datetime import date

from utils.test_data import unique_alpha, unique_suffix


def _suffix():
    return unique_suffix()


PAGE_FORM_CHECKS = [
    {
        "name": "dashboard",
        "path": "dashboard",
        "verify_buttons": [],
        "steps": [],
    },
    {
        "name": "branches",
        "path": "branches/",
        "verify_buttons": ["Add Branch"],
        "steps": [
            {
                "button": "Add Branch",
                "fields": {
                    "id_branch_name": lambda: f"Br{unique_alpha(4)}",
                    "id_branch_code": lambda: f"BR{unique_alpha(3)}",
                    "id_manager_name": "Manager",
                    "id_phone_number": "9876543210",
                    "id_address": "Test Street",
                    "id_city": "Chennai",
                    "id_state": "Tamil Nadu",
                    "id_pincode": "600001",
                    "id_open_date": date.today().isoformat(),
                },
                "selects": {"id_shop_type": 1, "id_status": "active"},
                "close_modal": True,
            }
        ],
    },
    {
        "name": "users",
        "path": "users/",
        "verify_buttons": ["Add User"],
        "steps": [
            {
                "button": "Add User",
                "fields": {
                    "full_name": lambda: f"Auto User {_suffix()}",
                    "email": lambda: f"auto{_suffix()}@test.com",
                    "username": lambda: f"user{_suffix()}",
                    "password": "Test@12345",
                },
                "name_fields": {"phone_number": "9876543211"},
                "name_selects": {"role": "manager", "branch": 1},
                "close_modal": True,
            }
        ],
    },
    {
        "name": "products",
        "path": "products/",
        "verify_buttons": ["Manage Categories", "Add Product"],
        "steps": [
            {
                "button": "Manage Categories",
                "fields": {"newCatInput": lambda: f"Cat{unique_alpha(4)}"},
                "close_modal": True,
            },
            {
                "button": "Add Product",
                "reload_page": True,
                "name_fields": {
                    "product_name": lambda: f"Auto Product {_suffix()}",
                    "sku": lambda: f"SKU{_suffix()}",
                    "barcode": lambda: f"BC{_suffix()}",
                    "hsn_code": "1234",
                    "purchase_price": "100",
                    "selling_price": "150",
                    "branch_qty_3": "10",
                    "branch_qty_4": "10",
                },
                "name_selects": {"gst_rate": 1, "product_type": 1, "category": 1},
                "close_modal": True,
            },
        ],
    },
    {
        "name": "inventory",
        "path": "admin-stock-transfers/",
        "verify_buttons": ["Stock Transfers", "Purchase Requests"],
        "steps": [
            {"button": "Stock Transfers"},
            {"button": "Purchase Requests"},
        ],
    },
    {
        "name": "purchase",
        "path": "purchase/",
        "verify_buttons": ["Add New Purchase Order", "Purchase Orders", "Suppliers"],
        "steps": [
            {
                "button": "Suppliers",
            },
            {
                "button": "Add Supplier",
                "fields": {
                    "sup-name": lambda: f"Auto Supplier {_suffix()}",
                    "sup-email": lambda: f"supplier{_suffix()}@test.com",
                    "sup-phone": "9876543212",
                    "sup-gst": "29ABCDE1234F1Z5",
                },
                "close_modal": True,
            },
            {
                "button": "Purchase Orders",
            },
            {
                "button": "Add New Purchase Order",
                "fields": {
                    "po-date": date.today().isoformat(),
                    "prod-name": lambda: f"Auto Item {_suffix()}",
                    "prod-category": "Grocery",
                    "prod-price": "50",
                    "prod-qty": "5",
                },
                "selects": {"po-supplier": 1, "po-branch": 1, "po-payment": 1},
                "close_modal": True,
            },
        ],
    },
    {
        "name": "billing",
        "path": "billing/",
        "verify_buttons": ["Cash", "Card", "UPI", "Wallet", "Proceed"],
        "steps": [
            {
                "fields": {
                    "productSearch": "rice",
                    "custName": lambda: f"Auto Customer {_suffix()}",
                    "custPhone": "9876543213",
                },
                "click_buttons": ["Cash", "Card", "UPI", "Wallet"],
            }
        ],
    },
    {
        "name": "invoices",
        "path": "invoices/",
        "verify_buttons": ["Search"],
        "steps": [
            {
                "placeholder_fields": {
                    "Search invoice": "test",
                },
                "button": "Search",
            }
        ],
    },
    {
        "name": "customers",
        "path": "customers/",
        "verify_buttons": ["Add Customer"],
        "steps": [
            {
                "button": "Add Customer",
                "fields": {
                    "add_name": lambda: f"Auto Customer {_suffix()}",
                    "add_phone": "9876543214",
                    "add_email": lambda: f"cust{_suffix()}@test.com",
                    "add_pts": "10",
                },
                "close_modal": True,
            }
        ],
    },
    {
        "name": "sales_report",
        "path": "reports/sales/",
        "verify_buttons": ["Export Excel", "Print", "Export"],
        "steps": [],
    },
    {
        "name": "settings",
        "path": "settings/",
        "verify_buttons": ["General", "Save Changes"],
        "steps": [
            {
                "button": "General",
                "name_fields": {
                    "shop_name": lambda: f"Shop{unique_alpha(4)}",
                    "gst_number": "29ABCDE1234F1Z5",
                    "street_address": "Test Street",
                    "city": "Chennai",
                    "state": "Tamil Nadu",
                    "pincode": "600001",
                    "invoice_prefix": "INV",
                },
            },
        ],
    },
]
