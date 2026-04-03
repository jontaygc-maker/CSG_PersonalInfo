import streamlit as st


st.set_page_config(
    page_title="Customs@SG Personal Information Prototype",
    page_icon="🛬",
    layout="centered",
)

DECLARATION_OPTIONS = ["Traveller", "Crew Member", "Commercial"]
DOCUMENT_OPTIONS = ["NRIC", "FIN", "Passport"]

SYNTHETIC_SINGPASS_PROFILE = {
    "name": "Alicia Tan",
    "email": "alicia.tan@example.sg",
    "phone": "+65 9123 4567",
}

MANUAL_SECONDS_PER_FIELD = 12
BASELINE_FIELDS = 5
AUTOFILLED_FIELDS = 3


def init_state() -> None:
    if "singpass_retrieved" not in st.session_state:
        st.session_state.singpass_retrieved = False
    if "imp_name" not in st.session_state:
        st.session_state.imp_name = ""
    if "imp_email" not in st.session_state:
        st.session_state.imp_email = ""
    if "imp_phone" not in st.session_state:
        st.session_state.imp_phone = ""


def estimated_minutes(field_count: int) -> float:
    return (field_count * MANUAL_SECONDS_PER_FIELD) / 60


def render_current_ui() -> None:
    st.subheader("Current UI - Traditional long form")
    st.caption("All details are entered manually.")

    with st.form("current_ui_form"):
        st.selectbox("Type of Declaration", DECLARATION_OPTIONS, index=0)
        st.selectbox("Travel Document Type", DOCUMENT_OPTIONS, index=2)
        st.text_input("Name", placeholder="Enter Name")
        st.text_input("Email", placeholder="Enter Email Address")
        st.text_input("Phone", placeholder="Enter Phone Number")
        st.form_submit_button("Next", type="primary", use_container_width=True)


def render_improved_ui() -> None:
    st.subheader("Improved UI - Singpass autofill")
    st.caption("Step-based flow with fewer manual fields for Singpass users.")

    if not st.session_state.singpass_retrieved:
        step = 1
        progress_value = 0.25
        remaining_manual_fields = BASELINE_FIELDS
    else:
        step = 2
        progress_value = 0.75
        remaining_manual_fields = BASELINE_FIELDS - AUTOFILLED_FIELDS

    st.progress(progress_value)
    st.caption(
        f"Step {step} of 3  |  Estimated time remaining: "
        f"{estimated_minutes(remaining_manual_fields):.1f} minutes"
    )

    st.markdown("**Step 1: Choose travel details**")
    st.selectbox("Type of Declaration", DECLARATION_OPTIONS, index=0, key="imp_decl")
    st.selectbox("Travel Document Type", DOCUMENT_OPTIONS, index=2, key="imp_doc")

    st.markdown("**Step 2: Personal details**")
    if st.button("Retrieve details with Singpass", use_container_width=True):
        st.session_state.singpass_retrieved = True
        st.session_state.imp_name = SYNTHETIC_SINGPASS_PROFILE["name"]
        st.session_state.imp_email = SYNTHETIC_SINGPASS_PROFILE["email"]
        st.session_state.imp_phone = SYNTHETIC_SINGPASS_PROFILE["phone"]
        st.success("Details retrieved successfully from Singpass (synthetic data).")

    if st.session_state.singpass_retrieved:
        st.info("Name: Retrieved from Singpass")
        st.text_input("Name", value=st.session_state.imp_name, disabled=True)

        st.info("Email: Retrieved from Singpass")
        st.text_input("Email", value=st.session_state.imp_email, disabled=True)

        st.info("Phone: Retrieved from Singpass")
        st.text_input("Phone", value=st.session_state.imp_phone, disabled=True)
        st.caption("Personal info fields are locked to reduce manual typing.")
    else:
        st.text_input("Name", placeholder="Enter Name", key="imp_name")
        st.text_input("Email", placeholder="Enter Email Address", key="imp_email")
        st.text_input("Phone", placeholder="Enter Phone Number", key="imp_phone")

    st.markdown("**Step 3: Review and submit**")
    if st.button("Next", type="primary", use_container_width=True, key="improved_next"):
        st.success("Prototype flow complete. Proceed to arrival information.")


def render_comparison() -> None:
    manual_fields_current = BASELINE_FIELDS
    if st.session_state.singpass_retrieved:
        manual_fields_improved = BASELINE_FIELDS - AUTOFILLED_FIELDS
    else:
        manual_fields_improved = BASELINE_FIELDS

    saved_fields = manual_fields_current - manual_fields_improved
    time_saved_minutes = estimated_minutes(saved_fields)

    st.markdown("---")
    st.subheader("Comparison")
    col1, col2, col3 = st.columns(3)
    col1.metric("Manual fields (Current UI)", manual_fields_current)
    col2.metric("Manual fields (Improved UI)", manual_fields_improved)
    col3.metric("Estimated time saved", f"{time_saved_minutes:.1f} min")

    st.caption(
        "Estimate assumes 12 seconds per manually entered field. "
        "Synthetic data only; no real Singpass integration."
    )


def main() -> None:
    init_state()

    st.title("Customs@SG Personal Information")
    st.caption("Prototype for comparing manual form entry vs. Singpass-assisted autofill.")

    current_tab, improved_tab = st.tabs(
        ["Current UI (Traditional)", "Improved UI (Singpass Autofill)"]
    )

    with current_tab:
        render_current_ui()

    with improved_tab:
        render_improved_ui()

    render_comparison()


if __name__ == "__main__":
    main()

