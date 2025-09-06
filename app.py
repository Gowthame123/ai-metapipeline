import streamlit as st
import search
import add_edit
import ai_assistant
from collections import defaultdict
import uuid
import database

# Set page configuration
st.set_page_config(layout="wide", page_title="Metadata Pipeline Manager")

# Initialize the database
database.init_db()

# Initialize session state for pipelines
if 'pipelines' not in st.session_state:
    st.session_state['pipelines'] = database.get_all_pipelines()

# Initialize other session state variables
if 'current_view' not in st.session_state:
    st.session_state['current_view'] = 'search' # Change default view to 'search'
if 'edit_pipeline_id' not in st.session_state:
    st.session_state['edit_pipeline_id'] = None
if 'current_pipeline_layer' not in st.session_state:
    st.session_state['current_pipeline_layer'] = "L0"
if 'owner' not in st.session_state:
    st.session_state['owner'] = ""    
if 'form_visible' not in st.session_state:
    st.session_state['form_visible'] = False

# Header and Navigation
st.title("Metadata Pipeline Manager")
st.write("Create, search, and manage metadata for your Databricks data pipelines")

col1, col2, col3, col4 = st.columns([1, 1, 1, 1])

with col1:
    if st.button("🔍 Search Pipelines", use_container_width=True):
        st.session_state.current_view = 'search'
with col2:
    if st.button("📝 Add/Edit Pipeline", use_container_width=True):
        st.session_state.current_view = 'add_edit'
        st.session_state.form_visible = False # Ensure dashboard view is shown
        st.session_state.edit_pipeline_id = None
        st.session_state.current_pipeline_layer = "L0"
with col3:
    if st.button("🤖 AI Assistant", use_container_width=True):
        st.session_state.current_view = 'ai_assistant'
with col4:
    if st.button("➕ New Pipeline", use_container_width=True, type="primary"):
        st.session_state.current_view = 'add_edit'
        st.session_state.form_visible = True # Go directly to form view
        st.session_state.edit_pipeline_id = None
        st.session_state.current_pipeline_layer = "L0"
        st.rerun()

st.markdown("---")

# Main content based on current view
if st.session_state.current_view == 'search':
    search.show()
elif st.session_state.current_view == 'add_edit':
    add_edit.show()
elif st.session_state.current_view == 'ai_assistant':
    ai_assistant.show()