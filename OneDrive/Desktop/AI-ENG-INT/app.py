from system_design import generate_system_design
import streamlit as st

from intent_extractor import extract_intent
from schema_generator import generate_schema
from validator import validate_schema
from repair_engine import repair_schema

st.title("AI Software Compiler")

user_prompt = st.text_area(
    "Enter your application requirement"
)

if st.button("Generate"):

    intent = extract_intent(user_prompt)
    system_design = generate_system_design(intent)
    st.subheader("System Design")
    st.json(system_design)

    schema = generate_schema(intent)

    errors = validate_schema(schema)

    repaired_schema = repair_schema(schema)

    st.subheader("Intent")
    st.json(intent)

    st.subheader("Generated Schema")
    st.json(schema)

    st.subheader("Validation Errors")
    st.write(errors)

    st.subheader("Final Repaired Schema")
    st.json(repaired_schema)