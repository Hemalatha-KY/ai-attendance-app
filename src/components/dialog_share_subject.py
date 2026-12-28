import io
import segno
import streamlit as st


@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code, base_url="ai-attendance-app-bpd8qmztwncicehzch2her"):
    app_domain = base_url.rstrip("/")
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header(f"Scan to Join — {subject_name}")

    qr = segno.make(join_url)
    out = io.BytesIO()
    qr.save(out, kind="png", scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Copy Link")
        st.code(join_url, language="text")
        st.code(subject_code, language="text")
        st.info("Copy this link to share on WhatsApp or Email")

    with col2:
        st.markdown("### Scan to Join")
        st.image(out.getvalue(), caption="QR code for class joining")