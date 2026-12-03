
import uuid
import sys
from pathlib import Path

import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

# Add the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from agent.graph import invoke_graph, resume_booking

st.set_page_config(page_title="Hotel Booking Assistant", layout="centered")
st.title("🏨Hotel Booking Assistant")

# Initialize session state
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "3952d8fe-c8f6-455c-8f44-9bad922e7b2e"


st.write("Thread ID:", st.session_state.thread_id)

if "edit_booking" not in st.session_state:
    st.session_state.edit_booking = False

if "pending_approval" not in st.session_state:
    st.session_state.pending_approval = False

if "messages" not in st.session_state:
    st.session_state.messages = []


# Helper to extract the latest AI response
def get_latest_ai_message(result):
    ai_messages = result.get("messages", [])

    for message in reversed(ai_messages):
        if isinstance(message, AIMessage):
            return message.content

    return ""


# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Human approval section
if st.session_state.pending_approval:

    interrupt_data = st.session_state.interrupt_result[
        "__interrupt__"
    ][0].value

    action_request = interrupt_data["action_requests"][0]
    booking = action_request["args"]

    st.divider()

    with st.container(border=True):

        st.subheader("📋 Booking Approval")
        st.caption("Please review the booking details before confirming.")

        if not st.session_state.edit_booking:


            st.markdown(f"**Guest Name:** {booking['customer_name']}")
            st.markdown(f"**Room Type:** {booking['room_type']}")
            st.markdown(f"**Check-in Date:** {booking['check_in_date']}")
            st.markdown(f"**Check-out Date:** {booking['check_out_date']}")

            st.divider()

            col1, col2, col3 = st.columns(3)

            with col1:
                if st.button("✅ Approve Booking", use_container_width=True):
                    try:
                        result = resume_booking(
                            {"type": "approve"},
                            st.session_state.thread_id
                        )

                        st.session_state.pending_approval = False
                        st.session_state.pop("interrupt_result", None)

                        latest_message = get_latest_ai_message(result)

                        if latest_message:
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": latest_message
                            })

                        st.rerun()

                    except Exception as e:
                        st.error(f"Approval error: {e}")

            with col2:
                if st.button("✏️ Edit", use_container_width=True):
                    st.session_state.edit_booking = True
                    st.rerun()

            with col3:
                if st.button("❌ Reject Booking", use_container_width=True):
                    try:
                        result = resume_booking(
                            {
                                "type": "reject",
                                "message": "Booking rejected."
                            },
                            st.session_state.thread_id
                        )

                        st.session_state.pending_approval = False
                        st.session_state.pop("interrupt_result", None)

                        latest_message = get_latest_ai_message(result)

                        if latest_message:
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": latest_message
                            })

                        st.rerun()

                    except Exception as e:
                        st.error(f"Rejection error: {e}")

        else:

            st.subheader("Edit Booking Details")

            with st.form("edit_booking_form"):

                customer_name = st.text_input(
                    "Guest Name",
                    value=booking["customer_name"]
                )

                room_type = st.selectbox(
                    "Room Type",
                    ["Standard", "Deluxe", "Suite"],
                    index=["Standard", "Deluxe", "Suite"].index(
                        booking["room_type"]
                    )
                )

                check_in_date = st.text_input(
                    "Check-in Date (YYYY-MM-DD)",
                    value=booking["check_in_date"]
                )

                check_out_date = st.text_input(
                    "Check-out Date (YYYY-MM-DD)",
                    value=booking["check_out_date"]
                )

                save, cancel = st.columns(2)

                with save:
                    save_changes = st.form_submit_button(
                        "Save Changes & Continue",
                        use_container_width=True
                    )

                with cancel:
                    cancel_edit = st.form_submit_button(
                        "Cancel Edit",
                        use_container_width=True
                    )

            if save_changes:

                if not customer_name.strip():
                    st.error("Guest name cannot be empty.")

                elif check_in_date >= check_out_date:
                    st.error("Check-out date must be after check-in date.")

                else:
                    try:
                        decision = {
                            "type": "edit",
                            "edited_action": {
                                "name": action_request["name"],
                                "args": {
                                    "customer_name": customer_name,
                                    "room_type": room_type,
                                    "check_in_date": check_in_date,
                                    "check_out_date": check_out_date
                                }
                            }
                        }

                        result = resume_booking(
                            decision,
                            st.session_state.thread_id
                        )

                        st.session_state.pending_approval = False
                        st.session_state.edit_booking = False
                        st.session_state.pop("interrupt_result", None)

                        latest_message = get_latest_ai_message(result)
                        if latest_message:
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": latest_message
                            })

                        st.rerun()

                    except Exception as e:
                        st.error(f"Edit error: {e}")

            if cancel_edit:
                st.session_state.edit_booking = False
                st.rerun()

# Chat input
if user_input := st.chat_input(
    "How can I help you?",
    disabled=st.session_state.pending_approval
):

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }

    try:
        with st.spinner("Thinking..."):

            response_state = invoke_graph(
                {"messages": [HumanMessage(content=user_input)]},
                config=config
            )

        # Check for HITL interrupt
        if response_state.get("__interrupt__"):

            st.session_state.pending_approval = True
            st.session_state.interrupt_result = response_state

            st.rerun()

        # Display normal AI response
        latest_ai_message = get_latest_ai_message(response_state)

        if latest_ai_message:

            st.session_state.messages.append({
                "role": "assistant",
                "content": latest_ai_message
            })

            with st.chat_message("assistant"):
                st.markdown(latest_ai_message)

    except Exception as e:
        st.error(f"Chat error: {e}")