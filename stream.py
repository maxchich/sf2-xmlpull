import streamlit as st
import streamlit.components.v1 as components

from sf22xml import convert_sf_to_xml
from xml22sf import convert_xml_to_sf

st.sidebar.title("Terminal Version")

try:
    with open("sf2xml.py", "rb") as f:
        sf2xml_file = f.read()

    st.sidebar.download_button(
        label="⬇ Download DAT → XML Terminal Script",
        data=sf2xml_file,
        file_name="sf2xml.py",
        mime="text/plain"
    )

    with open("xml2sf.py", "rb") as f:
        xml2sf_file = f.read()

    st.sidebar.download_button(
        label="⬇ Download XML → DAT Terminal Script",
        data=xml2sf_file,
        file_name="xml2sf.py",
        mime="text/plain"
    )

except FileNotFoundError:
    st.sidebar.warning("Terminal scripts not found.")

def copy_button(text):
    escaped = (
        text
        .replace("\\", "\\\\")
        .replace("`", "\\`")
        .replace("${", "\\${")
    )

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
        height=60
    )
    
st.title("SF2 DAT ↔ XML Converter")

st.write(
    "Convert Soundfall save files between DAT and XML formats."
)


mode = st.radio(
    "Choose conversion:",
    [
        "DAT → XML",
        "XML → DAT"
    ]
)

if mode == "DAT → XML":

    uploaded = st.file_uploader(
        "Upload DAT file",
        type=["dat"]
    )


    if uploaded:

        dat_text = uploaded.read().decode("utf-8")


        if st.button("Convert"):

            try:
                result = convert_sf_to_xml(dat_text)

                st.session_state.result = result

            except Exception as e:
                st.error(f"Conversion failed: {e}")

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

        xml_text = uploaded.read().decode("utf-8")


        if st.button("Convert"):

            try:
                result = convert_xml_to_sf(
                    xml_text,
                    version,
                    flag
                )

                st.session_state.result = result

            except Exception as e:
                st.error(f"Conversion failed: {e}")

if "result" in st.session_state:

    st.subheader("Output")

    result = st.session_state.result


    st.text_area(
        "Converted data",
        result,
        height=400
    )


    copy_button(result)


    if mode == "DAT → XML":
        filename = "converted.xml"
        mime = "application/xml"

    else:
        filename = "converted.dat"
        mime = "text/plain"


    st.download_button(
        label="Download File",
        data=result,
        file_name=filename,
        mime=mime
    )
