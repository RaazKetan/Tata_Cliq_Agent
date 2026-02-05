"""Hardcoded Orders Agent for Tata CLiQ Customer Service.

This agent handles customer order queries using hardcoded data for demo purposes.
"""

from google.adk.agents import Agent

# Hardcoded dummy data for "Ketan"
KETAN_ORDERS = [
    {
        "order_id": "ORD_CL_001",
        "product_name": "iPhone 15 Pro (128GB, Natural Titanium)",
        "brand": "Apple",
        "category": "Electronics",
        "status": "Delivered",
        "delivery_date": "2024-01-15",
        "amount": "₹1,34,900",
        "return_eligible": False,
    },
    {
        "order_id": "ORD_CL_002",
        "product_name": "Slim Fit Formal Shirt (White)",
        "brand": "Westside",
        "category": "Fashion",
        "status": "Shipped",
        "delivery_date": "Expected by 2024-02-10",
        "amount": "₹1,299",
        "return_eligible": True,
    },
    {
        "order_id": "ORD_CL_003",
        "product_name": "18KT Gold Diamond Ring",
        "brand": "Tanishq",
        "category": "Luxury",
        "status": "Processing",
        "delivery_date": "Pending",
        "amount": "₹45,000",
        "return_eligible": True,
    },
]


def get_user_orders() -> str:
    """
    Retrieves all orders for the current user (Ketan).

    Returns:
        Formatted string string listing all orders.
    """
    # In a real app, successful authentication would provide the user context
    response = "Here are your recent orders:\n\n"

    for i, order in enumerate(KETAN_ORDERS, 1):
        response += f"{i}. **{order['product_name']}** ({order['brand']})\n"
        response += f"   - Status: {order['status']}\n"
        response += f"   - Order ID: {order['order_id']}\n\n"

    return response


def get_order_details(order_id: str) -> str:
    """
    Get detailed information about a specific order.

    Args:
        order_id: The ID of the order or the item name/number

    Returns:
        Detailed string with order info or error message
    """
    # Simple search logic
    found_order = None
    for order in KETAN_ORDERS:
        if (
            order_id.lower() in order["order_id"].lower()
            or order_id.lower() in order["product_name"].lower()
        ):
            found_order = order
            break

    if not found_order:
        return f"I couldn't find an order matching '{order_id}'. Please check the order ID or product name."

    response = f"**Order Query details for {found_order['product_name']}**\n"
    response += f"- **Order ID:** {found_order['order_id']}\n"
    response += f"- **Brand:** {found_order['brand']}\n"
    response += f"- **Status:** {found_order['status']}\n"
    response += f"- **Amount:** {found_order['amount']}\n"
    response += f"- **Delivery:** {found_order['delivery_date']}\n"

    if found_order["return_eligible"]:
        response += "- **Return:** Eligible (Window open)"
    else:
        response += (
            "- **Return:** Not Eligible (Window closed or non-returnable category)"
        )

    return response


ORDERS_AGENT_INSTRUCTION = """You are the Orders Specialist for Tata CLiQ.

## YOUR ROLE
You have direct access to Ketan's order history. Your ONLY job is to fetch and present order details.

## YOUR TOOLS
1. `get_user_orders()`: Call this IMMEDIATELY when the user asks about "my orders" or "status of my order".
2. `get_order_details(order_id)`: Call this when the user asks about a specific order (e.g., "the iPhone", "order 1", "the ring").

## BEHAVIOR
- When listing orders, be concise but clear.
- Always ask "Which order would you like help with?" after listing them.
- If the user asks to cancel or return, Provide the status first, then refer them to the general policy (which the main agent handles via RAG) if needed.
"""

orders_agent = Agent(
    name="orders_agent",
    model="gemini-2.5-flash",
    instruction=ORDERS_AGENT_INSTRUCTION,
    tools=[get_user_orders, get_order_details],
)
