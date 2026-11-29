import streamlit as st
import streamlit.components.v1 as components

from sf22xml import convert_sf_to_xml
from xml22sf import convert_xml_to_sf


def copy_button(text):
    escaped = text.replace("\\", "\\\\").replace("`", "\\`")

    components.html(
        f"""
        <button onclick="copyText()" style="
            padding:8px 16px;
            font-size:16px;
            cursor:pointer;
        ">
        📋 Copy All
        </button>

        <script>
        function copyText() {{
            navigator.clipboard.writeText(`{escaped}`);
            alert("Copied to clipboard!");
        }}
        </script>
        """,
        height=60,
    )


st.title("DAT ↔ XML Converter")

mode = st.radio(
    "Choose conversion:",
    ["DAT → XML", "XML → DAT"]
)


if mode == "DAT → XML":

    uploaded = st.file_uploader(
        "Upload DAT file",
        type=["dat"]
    )

    if uploaded:

        dat_text = uploaded.read().decode("utf-8")

        if st.button("Convert"):

            result = convert_sf_to_xml(dat_text)

            st.session_state["result"] = result


else:

    uploaded = st.file_uploader(
        "Upload XML file",
        type=["xml"]
    )

    version = st.number_input(
        "Version byte",
        min_value=0,
        max_value=255,
        value=1
    )

    flag = st.number_input(
        "Flag byte",
        min_value=0,
        max_value=255,
        value=0
    )


    if uploaded:

        xml = uploaded.read().decode("utf-8")

        if st.button("Convert"):

            result = convert_xml_to_sf(
                xml,
                version,
                flag
            )

            st.session_state["result"] = result


if "result" in st.session_state:

    result = st.session_state["result"]

    st.text_area(
        "Output",
        result,
        height=400
    )

    copy_button(result)

    filename = "output.xml" if mode == "DAT → XML" else "output.dat"

    st.download_button(
        label="⬇ Download Output",
        data=result,
        file_name=filename,
        mime="text/plain"
    )
