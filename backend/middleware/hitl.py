
from langchain.agents.middleware import HumanInTheLoopMiddleware


hitl_middleware = HumanInTheLoopMiddleware(
    interrupt_on={
        "create_booking": {
            "allowed_decisions": ["approve", "edit", "reject"],
            "description": (
                "A new hotel booking is requested. "
                "Review the guest name, room type, check-in date, "
                "and check-out date before confirming the booking."
            ),
        },
    },
    description_prefix="Hotel booking requires human approval",
)
