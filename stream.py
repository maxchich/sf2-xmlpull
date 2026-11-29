import streamlit as st

from sf22xml import convert_sf_to_xml
from xml22sf import convert_xml_to_sf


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

            st.text_area(
                "Output",
                result,
                height=400
            )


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

            st.text_area(
                "Output",
                result,
                height=400
            )
