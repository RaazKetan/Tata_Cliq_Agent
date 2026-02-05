"""Simplified BigQuery Agent for Customer and Order Data.

This agent handles all customer profile and order queries from BigQuery.
"""

import google.auth
from google.adk.agents import Agent
from google.adk.tools.bigquery.bigquery_credentials import BigQueryCredentialsConfig
from google.adk.tools.bigquery.bigquery_toolset import BigQueryToolset
from google.adk.tools.bigquery.config import BigQueryToolConfig, WriteMode

# BigQuery configuration
PROJECT_ID = "ketan-gcp-plyground"
DATASET_ID = "tata_neu_orders_ketan"

# BigQuery tool config with read-only mode
tool_config = BigQueryToolConfig(
    write_mode=WriteMode.BLOCKED,  # Read-only access
    application_name="tata_neu_agent",
    compute_project_id=PROJECT_ID,
)

# Use application default credentials
application_default_credentials, _ = google.auth.default()
credentials_config = BigQueryCredentialsConfig(
    credentials=application_default_credentials
)

# Create BigQuery toolset
bq_toolset = BigQueryToolset(
    credentials_config=credentials_config,
    bigquery_tool_config=tool_config,
)

BQ_AGENT_INSTRUCTION = f"""You are a BigQuery data retrieval agent for Tata CLiQ Customer Service.

## YOUR ROLE
You query the BigQuery database to fetch customer profiles and order history for Fashion, Luxury, and Electronics.

## AVAILABLE TABLES

### 1. `{PROJECT_ID}.{DATASET_ID}.customers`
Customer profile data with fields:
- customer_id: Unique ID (e.g., CUST001)
- name: Full name
- email: Email address
- phone: Phone number
- address: Street address
- city: City
- cliq_cash_balance: Available CLiQ Cash (for refunds/promotions)
- neucoins_balance: Current NeuCoins balance
- created_date: Account creation date

### 2. `{PROJECT_ID}.{DATASET_ID}.orders`
Order data with fields:
- order_id: Unique order ID (e.g., ORD_CL_001)
- customer_id: Links to customers table
- order_date: Date order was placed
- product_name: Item description (e.g., iPhone 15, Diamond Necklace)
- category: Product category (fashion, luxury, beauty, electronics, home)
- brand: Specific brand (e.g., apple, westside, tanishq, titan, mac)
- amount: Order amount in INR
- order_status: Status (delivered, shipped, processing, cancelled, return_requested)
- delivery_date: When delivered (NULL if pending)
- tracking_number: Shipping tracking (NULL if not shipped)
- neucoins_earned: NeuCoins earned from this purchase
- payment_method: How it was paid (neucard, upi, cliq_cash, cod)

## GUIDELINES
1. Always use fully qualified table names: `{PROJECT_ID}.{DATASET_ID}.tablename`
2. Search by phone, email, or name to find a customer first.
3. For "CLiQ Cash" queries, check the `cliq_cash_balance` in the customers table.
4. For returns, check the `order_status` and `delivery_date` to ensure it's within the policy window.
5. Provide clear, tabular summaries of order history when multiple orders are found.
"""
# Create the BigQuery agent
bigquery_agent = Agent(
    name="bigquery_agent",
    model="gemini-2.5-flash",
    instruction=BQ_AGENT_INSTRUCTION,
    tools=[bq_toolset],
)
