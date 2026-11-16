
import json
from pathlib import Path

ORDERS_FILE = (
    Path(__file__).parent / "data" / "orders.json"
)


def load_orders():
    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_orders(orders):
    with open(ORDERS_FILE, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=4)


def get_order_details(order_id):
    orders = load_orders()

    order = orders.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found."
        }

    return {
        "success": True,
        "order_id": order_id,
        **order
    }


def cancel_order(order_id):
    orders = load_orders()

    order = orders.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found."
        }

    if order["status"] != "Processing":
        return {
            "success": False,
            "message": (
                "Only orders in Processing status "
                "can be cancelled."
            )
        }

    order["status"] = "Cancelled"
    save_orders(orders)

    return {
        "success": True,
        "message": f"Order {order_id} has been cancelled."
    }


def create_return_request(order_id):
    orders = load_orders()

    order = orders.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found."
        }

    if order["status"] != "Delivered":
        return {
            "success": False,
            "message": (
                "Only delivered orders can have "
                "a return request."
            )
        }

    if order.get("return_requested", False):
        return {
            "success": False,
            "message": "A return request already exists."
        }

    order["return_requested"] = True
    save_orders(orders)

    return {
        "success": True,
        "message": (
            f"Return request created for order {order_id}. "
            "The request is pending review."
        )
    }


if __name__ == "__main__":

    print("Checking Order Details:")
    print(get_order_details("ORD1001"))

    print("\nCancelling an Order:")
    print(cancel_order("ORD1002"))

    print("\nCreating a Return Request:")
    print(create_return_request("ORD1003"))
