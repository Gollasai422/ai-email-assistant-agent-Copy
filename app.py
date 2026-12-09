
import streamlit as st
from agent import EmailAssistantAgent

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MailMind AI | Email Assistant",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
/* ===== MAIN PAGE ===== */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: linear-gradient(135deg, #eef2ff, #f8fafc) !important;
    color: #172033 !important;
}

/* ===== MAIN PAGE TEXT ===== */
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4,
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] .stMarkdown,
[data-testid="stMain"] .stCaption,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] {
    color: #172033 !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: #111827 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #f9fafb !important;
}

/* ===== FIX ALL BUTTONS ===== */
[data-testid="stMain"] div[data-testid="stButton"] button,
[data-testid="stMain"] div[data-testid="stButton"] button * {
    background-color: #4f46e5 !important;
    color: #ffffff !important;
    border: none !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #ffffff !important;
}

[data-testid="stMain"] div[data-testid="stButton"] button {
    min-height: 46px !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    box-shadow: 0 3px 8px rgba(79, 70, 229, 0.18) !important;
}

[data-testid="stMain"] div[data-testid="stButton"] button:hover,
[data-testid="stMain"] div[data-testid="stButton"] button:hover * {
    background-color: #3730a3 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* ===== TIP AND ALERT MESSAGES ===== */
[data-testid="stAlert"] {
    background-color: #dbeafe !important;
    border: 1px solid #93c5fd !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #1e3a8a !important;
    -webkit-text-fill-color: #1e3a8a !important;
}

/* ===== INPUTS AND PLACEHOLDERS ===== */
[data-testid="stMain"] input,
[data-testid="stMain"] textarea {
    background-color: #ffffff !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
}

[data-testid="stMain"] input::placeholder,
[data-testid="stMain"] textarea::placeholder {
    color: #64748b !important;
    -webkit-text-fill-color: #64748b !important;
    opacity: 1 !important;
}

/* ===== METRIC CARDS ===== */
[data-testid="stMetric"] {
    background: #ffffff !important;
    padding: 18px !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 16px !important;
}

[data-testid="stMetric"] * {
    color: #172033 !important;
}

/* ===== HERO BANNER ===== */
.hero {
    padding: 32px;
    border-radius: 22px;
    background: linear-gradient(120deg, #4338ca, #7c3aed);
    color: #ffffff !important;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(67, 56, 202, 0.18);
}

.hero h1 {
    color: #ffffff !important;
}

.hero p {
    color: #ede9fe !important;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Dashboard"

if "drafts" not in st.session_state:
    st.session_state.drafts = []

if "assistant" not in st.session_state:
    st.session_state.assistant = None

if "generated_subject" not in st.session_state:
    st.session_state.generated_subject = ""

if "generated_body" not in st.session_state:
    st.session_state.generated_body = ""

if "reply_subject" not in st.session_state:
    st.session_state.reply_subject = ""

if "reply_body" not in st.session_state:
    st.session_state.reply_body = ""

if "last_category" not in st.session_state:
    st.session_state.last_category = ""


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def navigate_to(target):
    st.session_state.nav_page = target


def get_assistant():
    if st.session_state.assistant is None:
        st.session_state.assistant = EmailAssistantAgent()

    return st.session_state.assistant


def save_draft(subject, body, category):
    subject = subject.strip()
    body = body.strip()

    if not subject or not body:
        st.warning("Please provide both a subject and email body.")
        return

    st.session_state.drafts.insert(
        0,
        {
            "subject": subject,
            "body": body,
            "category": category,
        },
    )

    st.success("Your draft has been saved successfully!")


def split_email(text):
    lines = text.strip().splitlines()
    subject = "Email Draft"
    body_lines = []

    found_subject = False
    found_body = False

    for line in lines:
        if not found_subject and line.strip().lower().startswith("subject:"):
            subject = line.split(":", 1)[1].strip()
            found_subject = True
            continue

        if found_subject and not found_body:
            if line.strip().lower() == "body:":
                found_body = True
                continue

            # If the model omitted "Body:", preserve the text.
            if line.strip():
                body_lines.append(line)

        else:
            body_lines.append(line)

    body = "\n".join(body_lines).strip()

    if not body:
        body = text.strip()

    return subject, body


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.markdown("# 📧 MailMind AI")
    st.caption("Your intelligent email workspace")
    st.divider()

    st.markdown("### WORKSPACE")

    pages = [
        "Dashboard",
        "Generate Email",
        "Suggest Reply",
        "Categorize Email",
        "Draft History",
    ]

    st.radio(
        "Navigate",
        pages,
        key="nav_page",
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown("### 🟢 Local AI")
    st.caption("Model: qwen2.5:3b")
    st.caption("Powered by Ollama + LangChain")
    st.caption("Drafts are created locally by your application.")

    st.divider()
    st.caption("MailMind AI · Email productivity assistant")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>MailMind AI ✨</h1>
        <p>
            Write smarter emails. Reply with confidence.
            Organize your inbox with AI.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

page = st.session_state.nav_page


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":
    st.subheader("Your workspace at a glance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Saved Drafts", len(st.session_state.drafts))

    with col2:
        st.metric("AI Tools", "3")

    with col3:
        st.metric("AI Model", "Qwen 2.5")

    st.markdown("### What would you like to do today?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### ✍️ Generate Email")
        st.write("Create polished emails from your ideas.")

        st.button(
            "Create an email",
            key="dashboard_generate",
            use_container_width=True,
            on_click=navigate_to,
            args=("Generate Email",),
        )

    with col2:
        st.markdown("#### 💬 Suggest Reply")
        st.write("Prepare a thoughtful response to an email.")

        st.button(
            "Write a reply",
            key="dashboard_reply",
            use_container_width=True,
            on_click=navigate_to,
            args=("Suggest Reply",),
        )

    with col3:
        st.markdown("#### 🏷️ Categorize Email")
        st.write("Identify work, personal, and urgent messages.")

        st.button(
            "Categorize now",
            key="dashboard_categorize",
            use_container_width=True,
            on_click=navigate_to,
            args=("Categorize Email",),
        )

    st.info(
        "Tip: Generate an email, review and edit it, "
        "then save it to your draft history."
    )


# --------------------------------------------------
# GENERATE EMAIL
# --------------------------------------------------

elif page == "Generate Email":
    st.subheader("✍️ Generate a Professional Email")
    st.write("Describe the message you want your AI assistant to write.")

    request = st.text_area(
        "Your instructions",
        placeholder=(
            "Example: Write a polite email requesting "
            "an extension for my assignment."
        ),
        height=140,
        key="generate_request",
    )

    if st.button("✨ Generate Email", type="primary"):
        if not request.strip():
            st.warning("Please describe the email you want to create.")
        else:
            try:
                with st.spinner("Writing your email..."):
                    result = get_assistant().generate_email(request)
                    subject, body = split_email(result)

                st.session_state.generated_subject = subject
                st.session_state.generated_body = body
                st.success("Email generated! Review it below.")

            except Exception as error:
                st.error(f"Could not generate the email: {error}")

    if st.session_state.generated_body:
        st.markdown("### Review and Edit Your Email")

        subject = st.text_input(
            "Email subject",
            key="generated_subject",
        )

        body = st.text_area(
            "Email body",
            key="generated_body",
            height=260,
        )

        st.button(
            "💾 Save Draft",
            key="save_generated_draft",
            type="primary",
            on_click=save_draft,
            args=(subject, body, "Generated Email"),
        )


# --------------------------------------------------
# SUGGEST REPLY
# --------------------------------------------------

elif page == "Suggest Reply":
    st.subheader("💬 Suggest an Email Reply")
    st.write("Paste an email and let AI prepare a suitable response.")

    original_email = st.text_area(
        "Original email",
        placeholder="Paste the email you received here...",
        height=180,
        key="original_email",
    )

    instructions = st.text_input(
        "Reply instructions (optional)",
        placeholder="Example: Keep it brief and friendly.",
        key="reply_instructions",
    )

    if st.button("✨ Generate Reply", type="primary"):
        if not original_email.strip():
            st.warning("Please paste the email you want to reply to.")
        else:
            try:
                with st.spinner("Preparing your reply..."):
                    result = get_assistant().suggest_reply(
                        original_email,
                        instructions,
                    )
                    subject, body = split_email(result)

                st.session_state.reply_subject = subject
                st.session_state.reply_body = body
                st.success("Reply generated! You can edit it below.")

            except Exception as error:
                st.error(f"Could not generate a reply: {error}")

    if st.session_state.reply_body:
        st.markdown("### Review and Edit Your Reply")

        subject = st.text_input(
            "Reply subject",
            key="reply_subject",
        )

        body = st.text_area(
            "Reply body",
            key="reply_body",
            height=260,
        )

        st.button(
            "💾 Save Reply Draft",
            key="save_reply_draft",
            type="primary",
            on_click=save_draft,
            args=(subject, body, "Suggested Reply"),
        )


# --------------------------------------------------
# CATEGORIZE EMAIL
# --------------------------------------------------

elif page == "Categorize Email":
    st.subheader("🏷️ Categorize an Email")
    st.write("Find out whether a message is Work, Personal, or Urgent.")

    email_text = st.text_area(
        "Email message",
        placeholder="Paste the email you want to categorize...",
        height=200,
        key="categorize_input",
    )

    if st.button("🔍 Categorize Email", type="primary"):
        if not email_text.strip():
            st.warning("Please enter an email first.")
        else:
            try:
                with st.spinner("Analyzing the email..."):
                    category = get_assistant().categorize_email(email_text)

                st.session_state.last_category = category

            except Exception as error:
                st.error(f"Could not categorize the email: {error}")

    category = st.session_state.last_category

    if category:
        if category == "Urgent":
            st.warning(f"🚨 Category: {category}")
        elif category == "Work":
            st.info(f"💼 Category: {category}")
        else:
            st.success(f"🏠 Category: {category}")


# --------------------------------------------------
# DRAFT HISTORY
# --------------------------------------------------

elif page == "Draft History":
    st.subheader("📂 Draft History")
    st.write("Review drafts saved during this app session.")

    if not st.session_state.drafts:
        st.info(
            "No saved drafts yet. Generate an email "
            "and save it to see it here."
        )
    else:
        st.metric("Total Saved Drafts", len(st.session_state.drafts))

        for index, draft in enumerate(st.session_state.drafts):
            with st.expander(
                f"{draft['subject']} — {draft['category']}"
            ):
                edited_subject = st.text_input(
                    "Subject",
                    value=draft["subject"],
                    key=f"history_subject_{index}",
                )

                edited_body = st.text_area(
                    "Email body",
                    value=draft["body"],
                    key=f"history_body_{index}",
                    height=180,
                )

                if st.button(
                    "Update Draft",
                    key=f"update_draft_{index}",
                ):
                    if edited_subject.strip() and edited_body.strip():
                        st.session_state.drafts[index]["subject"] = (
                            edited_subject.strip()
                        )
                        st.session_state.drafts[index]["body"] = (
                            edited_body.strip()
                        )
                        st.success("Draft updated.")
                        st.rerun()
                    else:
                        st.warning(
                            "Subject and body cannot be empty."
                        )

                st.caption(
                    "Drafts are stored in the current app session. "
                    "SQLite persistence will be added next."
                )
