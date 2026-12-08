import streamlit as st
import pandas as pd
import random
import os

st.title("Technical Support Ticketing System")

# =============================
# Select User Type
# =============================

user_type = st.selectbox(
    "Select User Type",
    ["Select", "User", "Admin"]
)

# =============================
# USER LOGIN
# =============================

if user_type == "User":

    st.subheader("User Login")

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login User"):

        if username == "user" and password == "user123":

            st.session_state["user_logged_in"] = True

        else:

            st.error("Invalid Username or Password")

    if st.session_state.get(
        "user_logged_in",
        False
    ):

        st.subheader(
            "Create Support Ticket"
        )

        employee_name = st.text_input(
            "Employee Name"
        )

        employee_email = st.text_input(
            "Employee Email"
        )

        issue_category = st.selectbox(
            "Issue Category",
            [
                "Hardware Issue",
                "Software Issue",
                "Network Issue",
                "Account Issue",
                "Other"
            ]
        )

        issue_description = st.text_area(
            "Issue Description"
        )

        if st.button("Submit Ticket"):

            if (
                employee_name == ""
                or employee_email == ""
                or issue_description == ""
            ):

                st.error(
                    "Please fill in all required fields."
                )

            else:

                ticket_id = random.randint(
                    1000,
                    9999
                )

                new_ticket = pd.DataFrame({
                    "TicketID": [ticket_id],
                    "EmployeeName": [employee_name],
                    "EmployeeEmail": [employee_email],
                    "IssueCategory": [issue_category],
                    "IssueDescription": [issue_description],
                    "Status": ["Open"]
                })

                if os.path.exists(
                    "Tickets.xlsx"
                ):

                    existing_data = pd.read_excel(
                        "Tickets.xlsx"
                    )

                    updated_data = pd.concat(
                        [
                            existing_data,
                            new_ticket
                        ],
                        ignore_index=True
                    )

                    updated_data.to_excel(
                        "Tickets.xlsx",
                        index=False
                    )

                else:

                    new_ticket.to_excel(
                        "Tickets.xlsx",
                        index=False
                    )

                st.success(
                    f"Ticket Created Successfully. Ticket ID: {ticket_id}"
                )

        st.subheader(
            "Check Ticket Status"
        )

        search_ticket_id = st.text_input(
            "Enter Ticket ID"
        )

        if st.button("Check Status"):

            if os.path.exists(
                "Tickets.xlsx"
            ):

                tickets = pd.read_excel(
                    "Tickets.xlsx"
                )

                try:

                    search_id = int(
                        search_ticket_id
                    )

                    result = tickets[
                        tickets["TicketID"]
                        == search_id
                    ]

                    if not result.empty:

                        st.success(
                            "Ticket Found"
                        )

                        st.write(
                            f"Status: {result.iloc[0]['Status']}"
                        )

                    else:

                        st.error(
                            "Ticket not found"
                        )

                except:

                    st.error(
                        "Invalid Ticket ID"
                    )

# =============================
# ADMIN LOGIN
# =============================

elif user_type == "Admin":

    st.subheader("Admin Login")

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login Admin"):

        if (
            username == "admin"
            and password == "admin123"
        ):

            st.session_state["admin_logged_in"] = True

        else:

            st.error(
                "Invalid Username or Password"
            )

    if st.session_state.get(
        "admin_logged_in",
        False
    ):

        st.subheader(
            "Employee Ticket Management"
        )

        if os.path.exists(
            "Tickets.xlsx"
        ):

            tickets = pd.read_excel(
                "Tickets.xlsx"
            )

            st.dataframe(
                tickets[
                    [
                        "TicketID",
                        "EmployeeName",
                        "IssueCategory",
                        "Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            st.subheader(
                "Update Ticket Status"
            )

            selected_ticket = st.selectbox(
                "Select Ticket ID",
                tickets["TicketID"]
            )

            new_status = st.selectbox(
                "New Status",
                [
                    "Open",
                    "In Progress",
                    "Closed"
                ]
            )

            if st.button(
                "Update Status"
            ):

                tickets.loc[
                    tickets["TicketID"]
                    == selected_ticket,
                    "Status"
                ] = new_status

                tickets.to_excel(
                    "Tickets.xlsx",
                    index=False
                )

                st.success(
                    "Status updated successfully"
                )

        else:

            st.error(
                "No tickets available"
            )